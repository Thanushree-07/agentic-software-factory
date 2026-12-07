def get_user_input():
    """Prompt user for temperature and direction, return raw strings."""
    temp = input("Enter temperature value: ")
    direction = input("Enter conversion direction (CtoF/FtoC): ")
    return temp, direction


def validate_temperature(temp_str):
    """Convert temperature string to float, raise ValueError on failure."""
    try:
        return float(temp_str)
    except Exception:
        raise ValueError("Temperature must be a numeric value.")


def validate_direction(dir_str):
    """Validate direction flag, case‑insensitive. Return normalized string."""
    if not isinstance(dir_str, str):
        raise ValueError("Direction must be 'CtoF' or 'FtoC'.")
    dir_lower = dir_str.strip().lower()
    if dir_lower == "ctof":
        return "CtoF"
    if dir_lower == "ftoc":
        return "FtoC"
    raise ValueError("Direction must be 'CtoF' or 'FtoC'.")


def c_to_f(celsius):
    """Convert Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


def f_to_c(fahrenheit):
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def format_result(original, converted, target_unit):
    """Return formatted conversion string with two decimal places.

    target_unit: "C" for Celsius result, "F" for Fahrenheit result.
    """
    if target_unit == "C":
        orig_unit = "\u00B0F"
        conv_unit = "\u00B0C"
    else:
        orig_unit = "\u00B0C"
        conv_unit = "\u00B0F"
    return f"{original:.2f} {orig_unit} = {converted:.2f} {conv_unit}"
