**files**  
- `main.py` – command‑line interface, orchestrates input, validation, conversion and output.  
- `conversion.py` – pure conversion logic and formatting helpers.  

**functions**  

| name | inputs | return value | description / behavior on invalid input |
|------|--------|--------------|------------------------------------------|
| `get_user_input()` | none | tuple (temperature_str, direction_str) | Prompts the user for a temperature value and a conversion flag (`CtoF` or `FtoC`). Returns the raw strings entered. |
| `validate_temperature(temp_str)` | `temp_str` (str) | float | Tries to convert `temp_str` to a float. If conversion fails, raises `ValueError` with message *“Temperature must be a numeric value.”* |
| `validate_direction(dir_str)` | `dir_str` (str) | str (`CtoF` or `FtoC`) | Checks that `dir_str` equals `CtoF` or `FtoC` (case‑insensitive). If not, raises `ValueError` with message *“Direction must be 'CtoF' or 'FtoC'.”* |
| `c_to_f(celsius)` | `celsius` (float) | float | Returns `celsius * 9 / 5 + 32`. |
| `f_to_c(fahrenheit)` | `fahrenheit` (float) | float | Returns `(fahrenheit - 32) * 5 / 9`. |
| `format_result(original, converted, target_unit)` | `original` (float), `converted` (float), `target_unit` (str – `"C"` or `"F"`) | str | Rounds both numbers to two decimal places and returns a string like `"25.00 °C = 77.00 °F"` (or the reverse). |

**data storage**  
No persistent storage is required. All values are kept in memory as local variables within the execution flow of `main.py`.

**how to run**  
```bash
python main.py
```  
The program will sequentially ask:

1. *Enter temperature value:* – user types a number (e.g., `-40`).  
2. *Enter conversion direction (CtoF/FtoC):* – user types `CtoF` or `FtoC`.  

If the inputs are valid, the program prints the formatted conversion result and exits. Invalid inputs produce the corresponding error message and the program terminates.