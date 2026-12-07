import io
import os
import time
import zipfile

import streamlit as st
from factory import main, APP_DIR

st.set_page_config(page_title="Agentic Software Factory", layout="wide")

st.markdown(
    """
    <style>
    .block-container {max-width: 980px; padding-top: 2rem;}
    .hero {text-align: center; margin: 2.5rem 0 1.5rem 0;}
    .hero h1 {font-size: 2.1rem; margin-bottom: 0.3rem;}
    .hero p {opacity: 0.7;}
    </style>
    """,
    unsafe_allow_html=True,
)

EXAMPLES = [
    ("Simple calculator", "a simple calculator that does addition and subtraction"),
    ("Unit converter", "a unit converter for km to miles and kg to pounds"),
    ("Word counter", "a word counter that counts words in a typed sentence"),
]

if "runs" not in st.session_state:
    st.session_state.runs = []
if "pending" not in st.session_state:
    st.session_state.pending = None


# ---------- helpers ----------
def collect_files():
    files = {}
    if os.path.isdir(APP_DIR):
        for name in sorted(os.listdir(APP_DIR)):
            path = os.path.join(APP_DIR, name)
            if os.path.isfile(path) and name.endswith((".py", ".md", ".txt")):
                with open(path, encoding="utf-8", errors="replace") as f:
                    files[name] = f.read()
    return files


def make_zip(files):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for name, text in files.items():
            z.writestr(name, text)
    return buf.getvalue()


def show_stage(title, text):
    with st.expander(title, expanded=False):
        if title.startswith("3.") or "pytest" in title.lower():
            st.code(text, language="text")
        else:
            st.markdown(text)


def show_result(run, idx):
    if run["crash"]:
        st.error(f"The factory crashed: {run['crash'][:300]}")
    c1, c2, c3 = st.columns(3)
    c1.metric("Tests pass", "Yes" if run["passed"] else "No")
    c2.metric("Fix attempts", run["attempts"])
    c3.metric("Time", f"{run['seconds']} s")
    if run["note"]:
        st.warning(run["note"][:300])

    files = run["files"]
    if files:
        st.markdown("**Generated files**")
        tabs = st.tabs(list(files.keys()))
        for tab, (name, text) in zip(tabs, files.items()):
            with tab:
                st.code(text, language="python" if name.endswith(".py") else "text")
        st.download_button(
            "Download workspace (.zip)",
            data=make_zip(files),
            file_name="generated_app.zip",
            mime="application/zip",
            key=f"dl_{idx}",
        )
    else:
        st.info("No files were generated.")


def show_run(run, idx):
    with st.chat_message("user"):
        st.markdown(run["idea"])
    with st.chat_message("assistant"):
        for title, text in run["stages"]:
            show_stage(title, text)
        show_result(run, idx)


# ---------- sidebar ----------
with st.sidebar:
    st.title("Software Factory")
    st.caption("Requirements > Design > Code > Test > Debug")
    if st.button("New chat", use_container_width=True):
        st.session_state.runs = []
        st.session_state.pending = None
        st.rerun()

    st.markdown("**History**")
    if not st.session_state.runs:
        st.caption("No runs yet.")
    for i, r in enumerate(reversed(st.session_state.runs)):
        mark = "PASS" if r["passed"] else "FAIL"
        st.caption(f"[{mark}] {r['idea'][:40]}")

    st.divider()
    st.caption(
        "Agents: Requirements, Design, Coder, Tester, Debugger. "
        "Pass or fail is decided by real pytest, not by the model."
    )

# ---------- main area ----------
if not st.session_state.runs and st.session_state.pending is None:
    st.markdown(
        '<div class="hero"><h1>What do you want to build?</h1>'
        "<p>Describe an app. A team of AI agents will plan, code, test and fix it.</p></div>",
        unsafe_allow_html=True,
    )
    cols = st.columns(3)
    for col, (label, text) in zip(cols, EXAMPLES):
        with col:
            if st.button(label, use_container_width=True, help=text):
                st.session_state.pending = text
                st.rerun()

for i, run in enumerate(st.session_state.runs):
    show_run(run, i)

typed = st.chat_input("Describe the app you want to build...")
idea = st.session_state.pending or typed
st.session_state.pending = None

if idea:
    with st.chat_message("user"):
        st.markdown(idea)

    with st.chat_message("assistant"):
        status = st.status("Agents are working...", expanded=True)
        box = st.container()
        stages = []

        def emit(title, text):
            stages.append((title, text))
            status.write(f"Finished: {title}")
            with box:
                show_stage(title, text)

        start = time.time()
        crash = None
        try:
            result = main(idea, emit=emit)
        except Exception as e:
            result = {"passed": False, "attempts": "-", "note": ""}
            crash = str(e)
        seconds = round(time.time() - start)

        if crash:
            status.update(label="Factory crashed", state="error")
        elif result["passed"]:
            status.update(label="Finished: all tests pass", state="complete")
        else:
            status.update(label="Finished: tests still failing", state="error")

    st.session_state.runs.append(
        {
            "idea": idea,
            "stages": stages,
            "passed": result["passed"],
            "attempts": result["attempts"],
            "note": result["note"],
            "seconds": seconds,
            "crash": crash,
            "files": collect_files(),
        }
    )
    st.rerun()