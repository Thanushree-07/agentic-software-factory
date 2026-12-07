**files**  
1. `main.py` – entry point, contains the main loop and user interaction.  
2. `utils.py` – helper functions for input, validation, calculation, and output.  

---

**functions**  

| Name | Inputs | Return value | Description | Invalid‑input behavior |
|------|--------|--------------|-------------|------------------------|
| `get_number(prompt)` | `prompt` (str) | `float` | Prompts the user with `prompt`, reads a line, attempts to convert to a float. | If conversion fails, prints “Invalid number, try again.” and repeats until a valid float is entered. |
| `get_operation()` | – | `str` | Asks the user to enter “+” or “-”. | If the input is not “+” or “-”, prints “Invalid operation, choose + or -.” and repeats. |
| `calculate(a, b, op)` | `a` (float), `b` (float), `op` (str) | `float` | Returns `a + b` if `op` is “+”, otherwise returns `a - b`. | None – operation is guaranteed to be valid by `get_operation()`. |
| `display_result(result)` | `result` (float) | – | Prints “Result: <result>” to the console. | None. |
| `main_loop()` | – | – | Repeatedly: 1) get two numbers, 2) get operation, 3) calculate, 4) display, 5) ask to continue or exit. | If the user types “q” or “exit” at the continuation prompt, the loop ends. |
| `exit_program()` | – | – | Prints “Good‑bye!” and terminates the program. | None. |

---

**data storage**  
All calculations are kept in memory during a session.  
`history` – a list of dictionaries, each with keys:  
- `a` (float) – first operand  
- `b` (float) – second operand  
- `op` (str) – “+” or “-”  
- `result` (float) – computed result  

The list is updated inside `main_loop()` after each calculation. No persistent storage is required.

---

**how to run**  
```bash
$ python main.py
```
The program will display prompts in the terminal.  
To exit at any time, type `q` or `exit` when asked whether to perform another calculation.