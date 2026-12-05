def get_positive_float(prompt: str) -> float:
    """Prompt the user and return a positive float.
    Raises ValueError with a descriptive message for invalid input.
    """
    value_str = input(prompt)
    try:
        value = float(value_str)
    except ValueError:
        raise ValueError(f"Invalid input '{value_str}': not a number.")
    if value <= 0:
        raise ValueError(f"Invalid input '{value}': must be greater than zero.")
    return value


def convert_km_to_miles(km: float) -> float:
    """Convert kilometers to miles. Raises ValueError if km is not positive."""
    if km <= 0:
        raise ValueError("Kilometers must be a positive number.")
    return km * 0.621371


def convert_kg_to_pounds(kg: float) -> float:
    """Convert kilograms to pounds. Raises ValueError if kg is not positive."""
    if kg <= 0:
        raise ValueError("Kilograms must be a positive number.")
    return kg * 2.20462


def format_result(value: float) -> str:
    """Return the value rounded to two decimal places as a string."""
    return f"{value:.2f}"


def display_results(miles: float, pounds: float) -> None:
    """Print formatted conversion results to stdout."""
    print(f"Miles: {format_result(miles)}")
    print(f"Pounds: {format_result(pounds)}")


def ask_continue() -> bool:
    """Prompt the user to continue. Returns True for 'y', False for 'n'."""
    while True:
        resp = input("Convert another value? (y/n): ").strip().lower()
        if resp == 'y':
            return True
        if resp == 'n':
            return False
        # any other input repeats the prompt
