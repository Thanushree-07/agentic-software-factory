import os
import streamlit as st
from factory import main, APP_DIR

st.set_page_config(page_title="Agentic Software Factory", layout="wide")
st.title("Agentic Software Factory")
st.caption("Requirements > Design > Code > Test > Debug loop")

idea = st.text_input(
    "What should the factory build?",
    "a simple calculator that does addition and subtraction",
)

if st.button("Build it", type="primary"):
    status = st.status("Running agents...", expanded=True)

    def emit(title, text):
        with status:
            st.write(f"Done: {title}")
        with st.expander(title, expanded=False):
            if title.startswith(("3.", "5. Final")):
                st.code(text)
            else:
                st.markdown(text)

    try:
        result = main(idea, emit=emit)
    except Exception as e:
        status.update(label="Factory crashed", state="error")
        st.error(f"Error: {e}")
        st.stop()

    if result["passed"]:
        status.update(label="Finished: all tests pass", state="complete")
    else:
        status.update(label="Finished: tests still failing", state="error")

    c1, c2 = st.columns(2)
    c1.metric("Tests pass", "Yes" if result["passed"] else "No")
    c2.metric("Fix attempts", result["attempts"])
    if result["note"]:
        st.warning(result["note"][:300])

    st.subheader("Generated files")
    py_files = [f for f in sorted(os.listdir(APP_DIR)) if f.endswith(".py")]
    if py_files:
        tabs = st.tabs(py_files)
        for tab, fname in zip(tabs, py_files):
            with tab:
                with open(os.path.join(APP_DIR, fname), encoding="utf-8") as f:
                    st.code(f.read(), language="python")
    else:
        st.info("No Python files were generated.")