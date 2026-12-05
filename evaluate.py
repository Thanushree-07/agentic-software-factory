import os
import shutil
import time
import traceback

from factory import main


IDEAS = {
    "calculator": "a simple calculator that does addition and subtraction",
    "unit_converter": "a unit converter for km to miles and kg to pounds",
    
}

os.makedirs("results",exist_ok=True)
rows=[]


for i,j in IDEAS.items():
    print(f"######EVALUATION :{i}#######")
    shutil.rmtree("logs",ignore_errors=True)
    start=time.time()
    try:
      r=main(j)
      finished=True
    except Exception as e:
       r={"passed":False,"attempts":"-","note":f"crash:{str(e)[:80]}"}
       finished=False
    seconds=round(time.time()-start)
    dest = f"results/{i}"
    shutil.rmtree(dest, ignore_errors=True)
    shutil.copytree("workspace", dest, dirs_exist_ok=True)
    if os.path.exists("logs"):
       shutil.copytree("logs", f"{dest}/logs", dirs_exist_ok=True)
    rows.append((i, finished, r["passed"], r["attempts"], seconds, r["note"]))
    time.sleep(10) 
    with open("results/results.md", "w", encoding="utf-8") as f:
        f.write("| Idea | Finished | Tests pass | Fix attempts | Time (s) | Note |\n")
        f.write("|---|---|---|---|---|---|\n")
        for row in rows:
            f.write("| " + " | ".join(str(x) for x in row) + " |\n")
    print(open("results/results.md", encoding="utf-8").read())



