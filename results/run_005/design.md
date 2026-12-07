**files**  
- main.py – entry point containing the CLI loop and all application functions.

**functions**  
1. `get_user_input() -> tuple[str, str]`  
   - Prompts the user for the first and second values and returns them as raw strings.  
   - On EOF or interrupt, returns a pair of empty strings to signal exit.  

2. `validate_number(value: str) -> float`  
   - Attempts to convert *value* to a float.  
   - Returns the float on success.  
   - Raises `ValueError` with message “Invalid number” if conversion fails.  

3. `add_numbers(a: float, b: float) -> float`  
   - Returns the arithmetic sum of *a* and *b*.  

4. `display_result(result: float) -> None`  
   - Prints “Result: {result}” to the console.  

5. `display_error(message: str) -> None`  
   - Prints “Error: {message}” to the console.  

6. `main_loop() -> None`  
   - Repeatedly calls `get_user_input`, validates both entries with `validate_number`, computes the sum via `add_numbers`, and shows the outcome with `display_result`.  
   - If validation fails, calls `display_error` and restarts the cycle.  
   - Accepts an empty input pair to break the loop (user exit).  
   - Provides a “reset” option by simply continuing the loop after each calculation.  

**data storage**  
- No persistent storage required.  
- A transient dictionary `state = {"last_a": None, "last_b": None, "last_result": None}` lives in memory during execution; it is updated after each successful calculation and cleared on reset (implicit by overwriting).  

**how to run**  
```bash
python3 main.py
```  
- The program starts a prompt:  
  `Enter first number (or press Enter to quit): `  
  `Enter second number (or press Enter to quit): `  
- After entering two valid numbers, the result is shown.  
- To perform another calculation, simply enter new numbers when prompted.  
- To exit, press Enter without typing a value at the first prompt.  