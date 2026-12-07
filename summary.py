from harness import load_runs

runs = load_runs()
passed = sum(1 for r in runs if r["passed"])
print(f"{passed} of {len(runs)} runs passed")
if runs:
    print("Average fix attempts:", sum(r["attempts"] for r in runs if isinstance(r["attempts"], int)) / len(runs))