**files**  
- `main.py` – entry point, orchestrates user interaction and calls calculator logic.  
- `calculator.py` – core arithmetic functions and validation helpers.  
- `ui.py` – simple console‑based UI (prompts, operation selector, result / error display).  

**functions**  

| File | Function | Inputs | Return | Description & invalid‑input handling |
|------|----------|--------|--------|--------------------------------------|
| `ui.py` | `prompt_number(label: str) -> float` | `label` – text shown to the user | numeric value (`float`) | Repeatedly asks the user for a number. If the entered text cannot be converted to a float, prints an error message and re‑prompts. |
| `ui.py` | `prompt_operation() -> str` | none | `'add'` or `'sub'` | Shows a short menu (`1) Add  2) Subtract`). Accepts `1`, `2`, `add`, `sub` (case‑insensitive). Any other input triggers an error message and re‑prompt. |
| `ui.py` | `show_result(value: float) -> None` | computed result | `None` | Prints the result in a clear line (`Result: <value>`). |
| `ui.py` | `show_error(message: str) -> None` | error text | `None` | Prints the message prefixed with `Error:`. |
| `calculator.py` | `calculate(a: float, b: float, op: str) -> float` | two numbers, operation keyword (`'add'` or `'sub'`) | result (`float`) | Performs `a + b` if `op` is `'add'`, otherwise `a - b`. If `op` is anything else, raises `ValueError`. Uses Python’s built‑in arithmetic which already handles very large numbers (arbitrary‑precision `int` and `float` overflow to `inf`). |
| `main.py` | `main() -> None` | none | `None` | Drives the program: calls `prompt_number` twice, `prompt_operation`, then `calculate`. On any raised exception it calls `show_error`. Finally calls `show_result`. Returns to the console when finished. |

**data storage**  
- No persistent storage is required. All values (`a`, `b`, `op`, `result`) exist only in memory as local variables within `main()`.  

**how to run**  
```bash
# From the directory containing the three files
python main.py
```
The program runs in the terminal. Interaction steps for the user:  

1. The program prints a label and waits for the first number.  
2. After a valid entry, it prompts for the second number.  
3. It then displays the operation menu and waits for the user’s choice.  
4. Once a valid operation is chosen, the result is shown instantly.  
5. If any entry is invalid, an error message appears and the program re‑asks that specific input.  

All interaction is keyboard‑only, making the tool accessible to screen‑readers and usable on both desktop and mobile terminal apps.