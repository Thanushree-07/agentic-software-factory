**files**  
- temperature_converter.py – main script that parses command‑line arguments, validates input, performs conversion and prints the result.  
- utils.py – helper functions for validation and conversion.  
- README.md – brief usage instructions (optional, not counted as code file).  

**functions**  

| name | inputs | return value | description |
|------|--------|--------------|-------------|
| `parse_args(argv: list[str]) -> tuple[float, str]` | command‑line argument list (excluding script name) | `(value, unit)` where `value` is a float and `unit` is “C” or “F” | Extracts the temperature value and unit from `argv`. Raises `ValueError` with a clear message if the number of arguments is not 2, the value cannot be converted to float, or the unit is not “C”/“F”. |
| `c_to_f(c: float) -> float` | temperature in Celsius | Fahrenheit temperature rounded to two decimals | Applies `F = C * 9/5 + 32` and rounds the result (`round(..., 2)`). |
| `f_to_c(f: float) -> float` | temperature in Fahrenheit | Celsius temperature rounded to two decimals | Applies `C = (F - 32) * 5/9` and rounds the result (`round(..., 2)`). |
| `format_result(value: float, unit: str, converted: float, target_unit: str) -> str` | original value, original unit, converted value, target unit | Human‑readable string | Returns a string like `"25 C = 77 F"` (space‑separated, no special symbols). |
| `main() -> None` | none (uses `sys.argv`) | `None` (prints to stdout or stderr) | Calls `parse_args`, selects the proper conversion function, builds the output with `format_result`, and prints it. On any `ValueError` prints the error message to stderr and exits with status 1. |
| `run() -> None` | none | `None` | Simple wrapper that calls `main()`; defined so the script can be executed with `python -m temperature_converter` (entry point). |

**data storage**  
No persistent storage is required; all data are kept in memory as function arguments/returns.  

**how to run**  
```bash
# From the directory containing the files
python -m temperature_converter 25 C
# or
python temperature_converter.py 77 F
```
The script reads the two arguments, validates them, prints the conversion, e.g.:

```
25 C = 77 F
```

Invalid input examples:

```bash
python -m temperature_converter twenty C
# -> Error: temperature value must be a number.

python -m temperature_converter 30 X
# -> Error: unit must be 'C' or 'F'.
```