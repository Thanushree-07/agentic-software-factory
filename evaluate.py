import time
from harness import run_and_record

IDEAS = {
    "calculator": "a simple calculator that does addition and subtraction",
    "unit_converter": "a unit converter for km to miles and kg to pounds",
    "word_counter": "a word counter that counts words in a typed sentence",
}

for name, idea in IDEAS.items():
    print(f"\n######## EVALUATING: {name} ########")
    print(run_and_record(idea))
    time.sleep(10)