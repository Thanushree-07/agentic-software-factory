**files**  
1. `calculator.py` – main module containing all logic.  
2. `cli.py` – command‑line interface that reads user input and prints the result.  
3. `__init__.py` – empty file to make the directory a package.

---

**functions**  

| Name | Inputs | Return value | Description | Invalid‑input behaviour |
|------|--------|--------------|-------------|------------------------|
| `parse_number(s)` | `s` – string | `float` | Converts a string to a float. | Raises `ValueError` with message `"Invalid number: <s>"`. |
| `validate_operation(op)` | `op` – string | `str` | Checks that `op` is one of `"+", "-", "*", "/"`. | Raises `ValueError` with message `"Unsupported operation: <op>"`. |
| `calculate(a, b, op)` | `a`, `b` – float, `op` – str | `float` or `str` | Performs `a op b`. For division, if `b == 0` returns the string `"Infinity"`. | Raises `ZeroDivisionError` only when `op` is `/` and `b == 0`; otherwise raises `ValueError`. |
| `format_result(result)` | `result` – float or str | `str` | Converts the numeric result to a string with no trailing zeros. If `result` is a string (error), returns it unchanged. | None. |
| `run_calculator()` | None | None | Orchestrates reading two numbers and an operation from the user, calls the above functions, and prints the formatted result or error. | Catches all exceptions and prints the exception message. |
| `main()` | None | None | Entry point for the script; simply calls `run_calculator()`. | None. |

---

**data storage**  
No persistent storage is required. All data lives in memory during a single execution. The only state is the two numeric operands and the operation string passed between functions.

---

**how to run**  
```bash
# From the directory containing calculator.py and cli.py
python cli.py
```
The program will prompt:

```
Enter first number: 
Enter second number: 
Enter operation (+ - * /): 
Result: <value or error message>
```

The user supplies the two numbers and the operation selector exactly as shown. No additional arguments are needed.