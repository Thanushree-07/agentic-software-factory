import os
import re
import io
import json
import queue
import zipfile
import threading

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse, Response
from groq import Groq
from dotenv import load_dotenv

from factory import APP_DIR, WORKSPACE
import harness

load_dotenv()
_client = Groq(api_key=os.getenv("GROQ_API_KEY"))
CHAT_MODEL = "openai/gpt-oss-120b"   # use a model you have quota for

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"],
                   allow_methods=["*"], allow_headers=["*"])


def read_dir(d):
    out = {}
    if os.path.isdir(d):
        for n in sorted(os.listdir(d)):
            p = os.path.join(d, n)
            if os.path.isfile(p) and n.endswith((".py", ".md", ".txt")):
                with open(p, encoding="utf-8", errors="replace") as f:
                    out[n] = f.read()
    return out


def live_files():
    return {"app": read_dir(APP_DIR), "docs": read_dir(WORKSPACE)}


def check_id(run_id):
    if not re.fullmatch(r"[A-Za-z0-9_-]+", run_id):
        raise HTTPException(400, "bad run id")


@app.get("/api/chat")
def chat(text: str):
    try:
        r = _client.chat.completions.create(
            model=CHAT_MODEL,
            temperature=0.5,
            messages=[
                {"role": "system", "content": (
                    "You are the assistant of a Software Factory: a team of AI agents "
                    "that turns a one-line app idea into tested Python code. "
                    "Chat briefly and naturally. If it fits, invite the user to "
                    "describe an app they want built.")},
                {"role": "user", "content": text},
            ],
        )
        return {"reply": r.choices[0].message.content or ""}
    except Exception as e:
        return {"reply": f"Sorry, I could not answer right now ({str(e)[:80]})."}


@app.get("/api/run")
def run(idea: str):
    if len(idea.split()) < 4:
        raise HTTPException(400, "That does not look like an app idea.")

    q = queue.Queue()

    def emit(title, text):
        q.put({"type": "stage", "title": title, "text": text, "files": live_files()})

    def work():
        row = harness.run_and_record(idea, emit=emit)
        q.put({"type": "done", "row": row, "files": live_files()})
        q.put(None)

    threading.Thread(target=work, daemon=True).start()

    def stream():
        while True:
            try:
                item = q.get(timeout=15)
            except queue.Empty:
                yield ": keepalive\n\n"
                continue
            if item is None:
                break
            yield f"data: {json.dumps(item)}\n\n"

    return StreamingResponse(stream(), media_type="text/event-stream")


@app.get("/api/runs")
def runs():
    return list(reversed(harness.load_runs()))


@app.get("/api/runs/{run_id}/files")
def run_files(run_id: str):
    check_id(run_id)
    base = f"results/{run_id}"
    return {"app": read_dir(f"{base}/app"), "docs": read_dir(base)}


@app.get("/api/runs/{run_id}/zip")
def run_zip(run_id: str):
    check_id(run_id)
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for name, text in read_dir(f"results/{run_id}/app").items():
            z.writestr(name, text)
    return Response(buf.getvalue(), media_type="application/zip",
                    headers={"Content-Disposition": f'attachment; filename="{run_id}.zip"'})