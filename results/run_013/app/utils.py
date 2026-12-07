def get_number(prompt):
    """Prompt the user for a numeric value.

    Repeats until a valid integer or decimal is entered.
    Returns the value as a float.
    """
    while True:
        try:
            value = input(prompt)
            return float(value)
        except ValueError:
            print("Invalid number, try again.")


def get_operation():
    """Prompt the user for an operation.

    Accepts '+' or '-' for addition or subtraction.
    Returns 'q' if the user wants to quit.
    """
    while True:
        op = input("Enter operation (+ or -) or q to quit: ").strip()
        if op in ('+', '-'):  # valid operation
            return op
        if op.lower() in ('q', 'exit'):
            return 'q'
        print("Invalid operation, try again.")


def calculate(a, op, b):
    """Perform the calculation based on the operation.

    Assumes op is either '+' or '-'.
    """
    return a + b if op == '+' else a - b


def display_result(a, op, b, result):
    """Print the calculation and its result."""
    print(f"Result: {a} {op} {b} = {result}")


def main_loop():
    """Main interactive loop.

    Repeatedly prompts for two numbers and an operation.
    Exits when the user enters 'q' or 'exit' at the operation prompt.
    """
    while True:
        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")
        op = get_operation()
        if op == 'q':
            print("Goodbye!")
            break
        result = calculate(a, op, b)
        display_result(a, op, b, result)


def run():
    """Entry point for the calculator."""
    print("Welcome to the Simple Calculator!")
    main_loop()
