**files**  
- `main.py` – entry point, orchestrates input, validation, calculation and output.  
- `validator.py` – functions that check numeric values and operator validity.  
- `calculator.py` – function that performs the arithmetic operation.  

**functions**  

1. **validator.parse_number(text)**  
   - *inputs*: `text` (str) – raw user entry for a number.  
   - *return*: `float` if conversion succeeds.  
   - *invalid input*: raises `ValueError` with message “Invalid number”.  

2. **validator.validate_operator(op)**  
   - *inputs*: `op` (str) – operator supplied by the user.  
   - *return*: `str` (`'+'` or `'-'`) when valid.  
   - *invalid input*: raises `ValueError` with message “Unsupported operator”.  

3. **calculator.compute(a, b, op)**  
   - *inputs*: `a` (float), `b` (float), `op` (str – `'+'` or `'-'`).  
   - *return*: `float` – result of `a + b` or `a - b`.  
   - *invalid input*: never raised (operator already validated).  

4. **main.get_user_input()**  
   - *inputs*: none.  
   - *return*: tuple `(str, str, str)` – raw strings for first number, second number, and operator, read via `input()`.  

5. **main.display_result(value)**  
   - *inputs*: `value` (float).  
   - *return*: none.  
   - *behavior*: prints the numeric result to stdout.  

6. **main.run()**  
   - *inputs*: none.  
   - *return*: none.  
   - *behavior*: calls `get_user_input`, uses `validator.parse_number` and `validator.validate_operator` to validate, invokes `calculator.compute`, and finally `display_result`.  
   - *invalid input*: catches `ValueError` from validators and prints the error message.  

**data storage**  
- No persistent storage; all values are kept in local variables within the execution flow of `main.run()`.  

**how to run**  
```bash
python main.py
```  
The program will prompt sequentially:  

```
Enter first number: 
Enter second number: 
Enter operator (+ or -): 
```  

After valid entries it prints the result, e.g., `Result: 12.5`.  
If validation fails it prints the corresponding error message and exits.