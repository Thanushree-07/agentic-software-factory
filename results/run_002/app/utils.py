import sys

def parse_args(argv: list[str]) -> tuple[float, str]:
    """Parse command‑line arguments.

    Args:
        argv: List of arguments *excluding* the script name.
    Returns:
        A tuple (value, unit) where value is a float and unit is "C" or "F".
    Raises:
        ValueError: If the argument count is not 2, the value cannot be
            converted to float, or the unit is not one of the allowed options.
    """
    if len(argv) != 2:
        raise ValueError("Error: exactly two arguments required.")
    value_str, unit = argv[0], argv[1].upper()
    try:
        value = float(value_str)
    except Exception:
        raise ValueError("Error: temperature value must be a number.")
    if unit not in ("C", "F"):
        raise ValueError("Error: unit must be 'C' or 'F'.")
    return value, unit

def c_to_f(c: float) -> float:
    """Convert Celsius to Fahrenheit, rounded to two decimals."""
    return round(c * 9 / 5 + 32, 2)

def f_to_c(f: float) -> float:
    """Convert Fahrenheit to Celsius, rounded to two decimals."""
    return round((f - 32) * 5 / 9, 2)

def format_result(value: float, unit: str, converted: float, target_unit: str) -> str:
    """Return a human‑readable conversion string.

    Example: "25 C = 77 F"
    """
    # Ensure original value is displayed without unnecessary decimal places
    orig = int(value) if value.is_integer() else value
    conv = int(converted) if isinstance(converted, float) and converted.is_integer() else converted
    return f"{orig} {unit} = {conv} {target_unit}"
