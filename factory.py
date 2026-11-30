import os
import sys
import shutil
import subprocess
from agents.requirements import requirement_gatherer
from agents.design import design_agent
from agents.coding_agent import coding_agent
from agents.testing_agent import  tester
from agents.debugging_agent import debugging_agent

WORKSPACE="workspace"
APP_DIR="workspace/app"
MAX_FIX_ATTEMPTS=3

def save(path,text):
    with open(path,"w",encoding="utf-8")as f:
        f.write(text)

def stage(title):
    print(f"\n*================={title}===============*")


def run_pytest():
    r=subprocess.run("python -m pytest -q",shell=True,capture_output=True,
                     text=True,timeout=60,cwd=APP_DIR)
    return r.returncode,r.stdout+r.stderr

def main(idea):
    shutil.rmtree(APP_DIR, ignore_errors=True)
    os.makedirs(APP_DIR, exist_ok=True)

    stage("1. REQUIREMENTS")
    spec = requirement_gatherer.run(idea)
    save(f"{WORKSPACE}/spec.md", spec)

    stage("2. DESIGN")
    design = design_agent.run(spec)
    save(f"{WORKSPACE}/design.md", design)

    stage("3. CODING")
    task = f"SPEC:\n{spec}\n\nDESIGN:\n{design}"
    coder_report = coding_agent.run(task)
    print(coder_report)
    if coder_report.startswith("STOPPED"):
        print("Coder hit its step limit. Stopping.")
        return

    stage("4. TESTING")
    test_task = f"SPEC:\n{spec}\n\nDESIGN:\n{design}\n\nCODER REPORT:\n{coder_report}"
    test_report = tester.run(test_task)
    save(f"{WORKSPACE}/test_report.md", test_report)
    print(test_report)


    stage("5. VERIFY AND FIX")
    code, output = run_pytest()
    attempt = 0
    while code != 0 and attempt < MAX_FIX_ATTEMPTS:
        attempt += 1
        print(f"Tests failed. Debug attempt {attempt}/{MAX_FIX_ATTEMPTS}")
        print(debugging_agent.run(f"TEST FAILURE REPORT:\n{output}"))
        code, output = run_pytest()

    save(f"{WORKSPACE}/final_pytest.txt", output)
    stage("RESULT")
    if code == 0:
        print(f"ALL TESTS PASS (fix attempts used: {attempt})")
    else:
        print("STILL FAILING after max attempts:\n", output)
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print('Usage: python factory.py "your app idea"')
        sys.exit(1)
    main(sys.argv[1])


# result=requirement_gatherer.run("a simple calculator that does addition and subraction ")

# os.makedirs("workspace",exist_ok=True)
# with open("workspace/spec.md","w",encoding="utf-8") as f:
#     f.write(result)

# print("saved to workspace")

# with open("workspace/spec.md","r",encoding="utf-8") as f:
#     data=f.read()

# design=design_agent.run(data)

# with open("workspace/design.md","w",encoding="utf-8") as f:
#     f.write(design)

# with open("workspace/spec.md", "r", encoding="utf-8") as f:
#     spec_text = f.read()
# with open("workspace/design.md", "r", encoding="utf-8") as f:
#     design_text = f.read()

# task = f"SPEC:\n{spec_text}\n\nDESIGN:\n{design_text}"
# # print(coding_agent.run(task))

# coder_report = coding_agent.run(task)
# print(coder_report)

# test_task = f"SPEC:\n{spec_text}\n\nDESIGN:\n{design_text}\n\nCODER REPORT:\n{coder_report}"
# test_report = tester.run(test_task)

# with open("workspace/test_report.md", "w", encoding="utf-8") as f:
#     f.write(test_report)
# print(test_report)



# def run_pytest():
#     r = subprocess.run("python -m pytest -q", shell=True, capture_output=True,
#                        text=True, timeout=60, cwd="workspace/app")
#     return r.returncode, r.stdout + r.stderr

# MAX_FIX_ATTEMPTS = 3
# code, output = run_pytest()

# attempt = 0
# while code != 0 and attempt < MAX_FIX_ATTEMPTS:
#     attempt += 1
#     print(f"Tests failed. Debug attempt {attempt}/{MAX_FIX_ATTEMPTS}")
#     report = debugging_agent.run(f"TEST FAILURE REPORT:\n{output}")
#     print(report)
#     code, output = run_pytest()      # re-check with real pytest

# if code == 0:
#     print("ALL TESTS PASS")
# else:
#     print("STILL FAILING after max attempts:\n", output)