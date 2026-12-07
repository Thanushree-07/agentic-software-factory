import os
import json
import time
import shutil
import threading

from factory import main, WORKSPACE

RESULTS = "results"
LOCK = threading.Lock()          


def load_runs():
    path = f"{RESULTS}/runs.json"
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return []


def _write_md(runs):
    with open(f"{RESULTS}/results.md", "w", encoding="utf-8") as f:
        f.write("| Run | Idea | Finished | Tests pass | Fix attempts | Time (s) | Note |\n")
        f.write("|---|---|---|---|---|---|---|\n")
        for r in runs:
            cells = [r["id"], r["idea"], r["finished"], r["passed"],
                     r["attempts"], r["seconds"], r["note"]]
            cells = [str(c).replace("|", "/").replace("\n", " ") for c in cells]
            f.write("| " + " | ".join(cells) + " |\n")


def run_and_record(idea, emit=None):
    with LOCK:
        os.makedirs(RESULTS, exist_ok=True)
        shutil.rmtree("logs", ignore_errors=True)
        start = time.time()
        finished = True
        try:
            r = main(idea, emit=emit)
        except Exception as e:
            finished = False
            r = {"passed": False, "attempts": "-", "note": f"crash: {str(e)[:80]}"}
        seconds = round(time.time() - start)

        runs = load_runs()
        run_id = f"run_{len(runs) + 1:03d}"
        dest = f"{RESULTS}/{run_id}"
        shutil.copytree(WORKSPACE, dest, dirs_exist_ok=True)
        if os.path.exists("logs"):
            shutil.copytree("logs", f"{dest}/logs", dirs_exist_ok=True)

        row = {"id": run_id, "idea": idea, "finished": finished,
               "passed": r["passed"], "attempts": r["attempts"],
               "seconds": seconds, "note": r["note"],
               "time": time.strftime("%Y-%m-%d %H:%M")}
        runs.append(row)
        with open(f"{RESULTS}/runs.json", "w", encoding="utf-8") as f:
            json.dump(runs, f, indent=2)
        _write_md(runs)
        return row