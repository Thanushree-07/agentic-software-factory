import os
import sys
import shutil
import subprocess

from agents.requirements import requirement_gatherer
from agents.design import design_agent
from agents.coding_agent import coding_agent
from agents.testing_agent import tester
from agents.debugging_agent import debugging_agent

WORKSPACE = "workspace"
APP_DIR = "workspace/app"
MAX_FIX_ATTEMPTS = 3


def save(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def stage(title):
    print(f"\n*================={title}===============*")


def run_pytest():
    r = subprocess.run("python -m pytest -q", shell=True, capture_output=True,
                       text=True, timeout=60, cwd=APP_DIR)
    return r.returncode, r.stdout + r.stderr


def read_app_code():
    parts = []
    for fname in sorted(os.listdir(APP_DIR)):
        if fname.endswith(".py") and not fname.startswith("test_"):
            with open(os.path.join(APP_DIR, fname), "r", encoding="utf-8") as f:
                parts.append(f"--- {fname} ---\n{f.read()}")
    return "\n\n".join(parts)


def main(idea, emit=None):
    def report(title, text=""):
        if emit:
            emit(title, text)

    shutil.rmtree(APP_DIR, ignore_errors=True)
    os.makedirs(APP_DIR, exist_ok=True)

    stage("1. REQUIREMENTS")
    spec = requirement_gatherer.run(idea)
    save(f"{WORKSPACE}/spec.md", spec)
    report("1. Requirements", spec)

    stage("2. DESIGN")
    design = design_agent.run(spec)
    save(f"{WORKSPACE}/design.md", design)
    report("2. Design", design)

    stage("3. CODING")
    task = f"SPEC:\n{spec}\n\nDESIGN:\n{design}"
    coder_report = coding_agent.run(task)
    print(coder_report)
    report("3. Coding", coder_report)
    if coder_report.startswith("STOPPED"):
        print("Coder stopped early.")
        return {"passed": False, "attempts": 0, "note": coder_report}

    stage("4. TESTING")
    code_text = read_app_code()
    test_task = (f"SPEC:\n{spec}\n\nDESIGN:\n{design}\n\n"
                 f"CODER REPORT:\n{coder_report}\n\nCODE:\n{code_text}")
    test_report = tester.run(test_task)
    save(f"{WORKSPACE}/test_report.md", test_report)
    print(test_report)
    report("4. Testing", test_report)
    tester_note = test_report if test_report.startswith("STOPPED") else ""

    stage("5. VERIFY AND FIX")
    code, output = run_pytest()
    attempt = 0
    while code != 0 and attempt < MAX_FIX_ATTEMPTS:
        attempt += 1
        print(f"Tests failed. Debug attempt {attempt}/{MAX_FIX_ATTEMPTS}")
        fix = debugging_agent.run(f"TEST FAILURE REPORT:\n{output}")
        print(fix)
        report(f"5. Debug attempt {attempt}", fix)
        code, output = run_pytest()

    save(f"{WORKSPACE}/final_pytest.txt", output)
    report("5. Final pytest", output)

    stage("RESULT")
    if code == 0:
        print(f"ALL TESTS PASS (fix attempts used: {attempt})")
    else:
        print("STILL FAILING after max attempts:\n", output)

    note = tester_note if code == 0 else (tester_note + " " + output[-80:]).strip()
    return {"passed": code == 0, "attempts": attempt, "note": note}


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print('Usage: python factory.py "your app idea"')
        sys.exit(1)
    main(sys.argv[1])