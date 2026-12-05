**files**  
- `calculator.py` – single executable script that contains all program logic and the entry‑point.  

**functions**  

| name | inputs | return value | description (behaviour on invalid input) |
|------|--------|--------------|------------------------------------------|
| `prompt_number(prompt: str) -> float` | text shown to the user | numeric value entered | Re‑asks the user until the input can be converted to a float; if the user enters an empty line, raises `KeyboardInterrupt` to abort. |
| `prompt_operator() -> str` | none | “+” or “‑” | Re‑asks the user until the entered character is exactly “+” or “‑”. Any other input causes the prompt to repeat with an error message. |
| `add(a: float, b: float) -> float` | two numbers | sum of *a* and *b* | Returns *a* + *b*. No special error handling needed because inputs are already validated. |
| `subtract(a: float, b: float) -> float` | two numbers | difference *a* ‑ *b* | Returns *a* ‑ *b*. |
| `calculate(a: float, b: float, op: str) -> float` | two numbers and an operator | result of the requested operation | Calls `add` if *op* is “+”, `subtract` if *op* is “‑”. If *op* is anything else (should never happen after validation) raises `ValueError` with a clear message. |
| `main() -> None` | none | None (writes to stdout) | Orchestrates the flow: calls `prompt_number` twice, `prompt_operator`, then `calculate`, and finally prints the numeric result. Catches unexpected exceptions and prints a generic error message. |

**data storage**  
- No persistent storage is required. All values (`a`, `b`, `op`, and the result) exist only in memory while the program runs.  

**how to run**  
```bash
# from a terminal in the directory that contains calculator.py
python3 calculator.py
```  

The program then interacts via the console:

1. **First prompt** – “Enter first number: ” → user types an integer or decimal.  
2. **Second prompt** – “Enter second number: ” → user types an integer or decimal.  
3. **Operator prompt** – “Enter operator (+ or -): ” → user types `+` or `-`.  
4. The program prints either the numeric result, e.g. `Result: 12.5`, or an error message if validation fails (the prompts will repeat until valid input is supplied).  

No additional arguments or configuration files are needed.