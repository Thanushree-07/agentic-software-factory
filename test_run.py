import os
from agents.requirements import requirement_gatherer
from agents.design import design_agent
from agents.coding_agent import coding_agent
from agents.testing_agent import  tester
import subprocess
from agents.debugging_agent import debugging_agent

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



def run_pytest():
    r = subprocess.run("python -m pytest -q", shell=True, capture_output=True,
                       text=True, timeout=60, cwd="workspace/app")
    return r.returncode, r.stdout + r.stderr

MAX_FIX_ATTEMPTS = 3
code, output = run_pytest()

attempt = 0
while code != 0 and attempt < MAX_FIX_ATTEMPTS:
    attempt += 1
    print(f"Tests failed. Debug attempt {attempt}/{MAX_FIX_ATTEMPTS}")
    report = debugging_agent.run(f"TEST FAILURE REPORT:\n{output}")
    print(report)
    code, output = run_pytest()      # re-check with real pytest

if code == 0:
    print("ALL TESTS PASS")
else:
    print("STILL FAILING after max attempts:\n", output)