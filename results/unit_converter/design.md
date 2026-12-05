files:
- main.py – entry point, runs the interaction loop and calls functions from utils.
- utils.py – contains input validation, conversion calculations and display helpers.

functions:
1. get_positive_float(prompt: str) -> float  
   - Reads a line from stdin using the supplied prompt.  
   - Returns the entered value as a float if it is numeric and > 0.  
   - On non‑numeric or non‑positive input raises ValueError with a descriptive message.

2. convert_km_to_miles(km: float) -> float  
   - Returns km * 0.621371.  
   - Assumes km is a positive float; if not, raises ValueError.

3. convert_kg_to_pounds(kg: float) -> float  
   - Returns kg * 2.20462.  
   - Assumes kg is a positive float; if not, raises ValueError.

4. format_result(value: float) -> str  
   - Returns the value rounded to two decimal places as a string.

5. display_results(miles: float, pounds: float) -> None  
   - Prints “Miles: <formatted miles>” and “Pounds: <formatted pounds>” to stdout.

6. ask_continue() -> bool  
   - Prompts the user with “Convert another value? (y/n): ”.  
   - Returns True for ‘y’ or ‘Y’, False for ‘n’ or ‘N’.  
   - Any other input repeats the prompt.

data storage:
- No persistent storage is required; all values are kept in memory for the duration of the program execution.

how to run:
1. Open a terminal and navigate to the directory containing the files.  
2. Execute the program with: `python3 main.py`  
3. Follow the on‑screen prompts to enter kilometers and kilograms, view the converted values, and choose to repeat or exit.