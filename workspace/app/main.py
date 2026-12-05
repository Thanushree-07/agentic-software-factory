from ui import (
    prompt_number,
    prompt_operation,
    show_result,
    show_error,
)
from calculator import calculate


def main() -> None:
    """Entry point for the console calculator.
    Prompts for two numbers and an operation, then shows the result.
    Errors are caught and displayed via show_error.
    """
    try:
        a = prompt_number("Enter first number")
        b = prompt_number("Enter second number")
        op = prompt_operation()
        result = calculate(a, b, op)
        show_result(result)
    except Exception as exc:
        show_error(str(exc))


if __name__ == "__main__":
    main()
