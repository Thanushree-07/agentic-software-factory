**files**  
1. `main.py` – entry point, contains the main loop and user interaction.  
2. `utils.py` – helper functions for input validation, calculation, and output formatting.  

**functions**  

| Name | Inputs | Return value | Description | Invalid‑input behaviour |
|------|--------|--------------|-------------|------------------------|
| `get_number(prompt)` | `prompt` – string | `float` | Prompts the user with `prompt`, reads a line, attempts to convert to `float`. | If conversion fails, prints “Invalid number, try again.” and returns `None`. |
| `get_operation()` | – | `str` | Prompts the user to enter “+” or “-”. | If input is not “+” or “-”, prints “Invalid operation, try again.” and returns `None`. |
| `calculate(a, b, op)` | `a` – float, `b` – float, `op` – str | `float` | Performs `a + b` if `op` is “+”, else `a - b`. | Assumes `op` is valid; called only after validation. |
| `format_result(a, op, b, res)` | `a` – float, `op` – str, `b` – float, `res` – float | `str` | Returns a string `Result: a op b = res` with numbers formatted to remove trailing zeros. | None. |
| `main_loop()` | – | – | Repeatedly: get two numbers, get operation, calculate, display result. After each calculation, asks “Continue? (y/n)”. Exits when user enters “n”, “q”, or “exit”. | Uses the helper functions; on `None` return from helpers, repeats the prompt. |
| `run()` | – | – | Calls `main_loop()`. | None. |

**data storage**  
No persistent storage is required. All data lives in local variables during a session.

**how to run**  
```bash
$ python main.py
```
The program will start, prompt for the first number, second number, and operation. After showing the result it will ask whether to continue. Enter `q`, `exit`, or `n` to terminate. All interaction occurs in the console.