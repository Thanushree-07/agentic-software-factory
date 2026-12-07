state = {"last_a": None, "last_b": None, "last_result": None}

def get_user_input():
    """Prompt for two numbers, return raw strings.
    Returns empty strings on EOF/interrupt to signal exit.
    """
    try:
        a = input("Enter first number (or press Enter to quit): ")
        if a == "":
            return "", ""
        b = input("Enter second number (or press Enter to quit): ")
        if b == "":
            return "", ""
        return a, b
    except (EOFError, KeyboardInterrupt):
        return "", ""

def validate_number(value):
    """Convert string to float, raise ValueError on failure."""
    try:
        return float(value)
    except Exception:
        raise ValueError("Invalid number")

def add_numbers(a, b):
    return a + b

def display_result(result):
    print(f"Result: {result}")

def display_error(message):
    print(f"Error: {message}")

def main_loop():
    while True:
        raw_a, raw_b = get_user_input()
        if raw_a == "" and raw_b == "":
            break
        try:
            a = validate_number(raw_a)
            b = validate_number(raw_b)
        except ValueError as e:
            display_error(str(e))
            continue
        result = add_numbers(a, b)
        display_result(result)
        state["last_a"] = a
        state["last_b"] = b
        state["last_result"] = result
        # loop continues for next calculation

if __name__ == "__main__":
    main_loop()
