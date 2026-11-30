**files**  
1. `calculator.py` – contains all functions and the program entry point.  

**functions**  
| name | inputs | return value | description | invalid‑input behaviour |
|------|--------|--------------|-------------|------------------------|
| `get_number(prompt)` | `prompt` (str) | `float` | Prompts the user with `prompt`, reads a line, attempts to convert to a float. | If conversion fails, prints “Invalid number. Please try again.” and repeats the prompt. |
| `get_operation()` | – | `str` | Prompts the user to enter “+” or “–”. | If the input is not “+” or “–”, prints “Invalid operation. Please enter '+' or '-'.” and repeats the prompt. |
| `calculate(num1, num2, op)` | `num1` (float), `num2` (float), `op` (str) | `float` | Returns `num1 + num2` if `op` is “+”, otherwise returns `num1 - num2`. | Assumes `op` is valid; no extra validation needed. |
| `display_result(result)` | `result` (float) | – | Prints “Result: \<result\>” to the console. |
| `ask_continue()` | – | `bool` | Asks the user “Do you want to calculate again? (y/n):”. Returns `True` if the user enters “y” or “Y”, otherwise `False`. | If the input is not “y”/“Y”/“n”/“N”, prints “Please enter 'y' or 'n'.” and repeats the prompt. |
| `main()` | – | – | Orchestrates the program: calls `get_number` twice, `get_operation`, `calculate`, `display_result`, and loops while `ask_continue()` is `True`. |

**data storage**  
All data are kept in local variables inside the functions; no external files or databases are used. The only persistent state is the loop control in `main()`.

**how to run**  
```bash
python calculator.py
```
The program will prompt the user for the two numbers, the operation, display the result, and then ask whether to perform another calculation. The user interacts entirely via the console.