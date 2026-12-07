import sys
from validator import parse_number, validate_operator
from calculator import compute


def get_user_input() -> tuple[str, str, str]:
    """Prompt user for two numbers and an operator, return raw strings."""
    first = input("Enter first number: ")
    second = input("Enter second number: ")
    op = input("Enter operator (+ or -): ")
    return first, second, op


def display_result(value: float) -> None:
    """Print the calculation result."""
    print(f"Result: {value}")


def run() -> None:
    """Main execution flow: get input, validate, compute, display or error."""
    try:
        raw_a, raw_b, raw_op = get_user_input()
        a = parse_number(raw_a)
        b = parse_number(raw_b)
        op = validate_operator(raw_op)
        result = compute(a, b, op)
        display_result(result)
    except ValueError as e:
        # Print error message and exit with non-zero status
        print(e)
        sys.exit(1)


if __name__ == "__main__":
    run()
