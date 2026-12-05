def prompt_number(label: str) -> float:
    """Prompt the user for a numeric input.
    Repeats until a valid float is entered.
    """
    while True:
        try:
            value = input(f"{label}: ")
            return float(value)
        except ValueError:
            print("Error: Invalid number. Please enter a numeric value.")


def prompt_operation() -> str:
    """Prompt the user to select an operation.
    Accepts '1', '2', 'add', 'sub' (case‑insensitive).
    Returns 'add' or 'sub'.
    """
    while True:
        print("Select operation:")
        print("  1) Add")
        print("  2) Subtract")
        choice = input("Enter choice: ").strip().lower()
        if choice in ("1", "add"):
            return "add"
        if choice in ("2", "sub"):
            return "sub"
        print("Error: Invalid selection. Please choose 1, 2, add, or sub.")


def show_result(value: float) -> None:
    """Display the calculation result."""
    print(f"Result: {value}")


def show_error(message: str) -> None:
    """Display an error message prefixed with 'Error:'."""
    print(f"Error: {message}")
