**files**  
1. `calculator.py` – main application script  
2. `utils.py` – helper functions for input validation and calculation  
3. `README.md` – usage instructions  

**functions**  

| Name | Inputs | Return value | Description & invalid‑input behavior |
|------|--------|--------------|--------------------------------------|
| `get_number(prompt)` | `prompt` (str) | `float` | Prompts user with `prompt`. If input is not a numeric string (int or decimal), prints “Invalid number, try again.” and repeats until a valid number is entered. |
| `get_operation()` | – | `str` | Prompts user “Enter operation (+ or –) or q to quit:”. If input is “+” or “–”, returns it. If input is “q” or “exit” (case‑insensitive), returns “q”. For any other input, prints “Invalid operation, try again.” and repeats. |
| `calculate(a, op, b)` | `a` (float), `op` (str), `b` (float) | `float` | Performs `a + b` if `op` is “+”, or `a - b` if `op` is “–”. No validation needed here because callers guarantee valid inputs. |
| `display_result(a, op, b, result)` | `a` (float), `op` (str), `b` (float), `result` (float) | – | Prints `Result: <a> <op> <b> = <result>` using the original numeric values. |
| `main_loop()` | – | – | Repeatedly: 1) call `get_number` twice, 2) call `get_operation`, 3) if operation is “q” exit loop, else call `calculate` and `display_result`. After each calculation, loop continues until user quits. |
| `run()` | – | – | Entry point that prints a welcome message and calls `main_loop()`. |

**data storage**  
No persistent storage is required. All data (numbers, operation, result) are kept in local variables within the functions.  

**how to run**  
```bash
# Ensure you are in the directory containing calculator.py
python calculator.py
```
The program will prompt for the first number, second number, and operation. Enter `q` or `exit` at the operation prompt to terminate the session.  

All requirements are satisfied by the functions above, and the design uses only Python’s standard library.