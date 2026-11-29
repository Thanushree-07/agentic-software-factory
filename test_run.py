import os
from agents.requirements import requirement_gatherer
from agents.design import design_agent
from agents.coding_agent import coding_agent

result=requirement_gatherer.run("a simple calculator that does addition and subraction ")

os.makedirs("workspace",exist_ok=True)
with open("workspace/spec.md","w",encoding="utf-8") as f:
    f.write(result)

print("saved to workspace")

with open("workspace/spec.md","r",encoding="utf-8") as f:
    data=f.read()

design=design_agent.run(data)

with open("workspace/design.md","w",encoding="utf-8") as f:
    f.write(design)

with open("workspace/spec.md", "r", encoding="utf-8") as f:
    spec_text = f.read()
with open("workspace/design.md", "r", encoding="utf-8") as f:
    design_text = f.read()

task = f"SPEC:\n{spec_text}\n\nDESIGN:\n{design_text}"
print(coding_agent.run(task))