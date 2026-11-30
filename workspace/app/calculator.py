#!/usr/bin/env python3

"""Simple calculator that performs addition or subtraction on two numbers.

The program repeatedly prompts the user for input, validates it, performs the
calculation, displays the result, and asks whether to continue.
"""


def get_number(prompt: str) -> float:
    """Prompt the user for a number and return it as a float.

    Repeats until a valid numeric value is entered.
    """
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Invalid number. Please try again.")


def get_operation() -> str:
    """Prompt the user to enter '+' or '-'.

    Repeats until a valid operation symbol is entered.
    """
    while True:
        op = input("Enter operation ('+' or '-'): ")
        if op in ('+', '-'):  # valid
            return op
        print("Invalid operation. Please enter '+' or '-'.")


def calculate(num1: float, num2: float, op: str) -> float:
    """Return the result of adding or subtracting two numbers.

    Assumes op is either '+' or '-'.
    """
    return num1 + num2 if op == '+' else num1 - num2


def display_result(result: float) -> None:
    """Print the calculation result in a user‑friendly format."""
    print(f"Result: {result}")


def ask_continue() -> bool:
    """Ask the user whether to perform another calculation.

    Returns True for 'y' or 'Y', False for 'n' or 'N'.
    Repeats until a valid response is entered.
    """
    while True:
        choice = input("Do you want to calculate again? (y/n): ")
        if choice in ('y', 'Y'):
            return True
        if choice in ('n', 'N'):
            return False
        print("Please enter 'y' or 'n'.")


def main() -> None:
    """Main program loop."""
    while True:
        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")
        op = get_operation()
        result = calculate(num1, num2, op)
        display_result(result)
        if not ask_continue():
            break


if __name__ == "__main__":
    main()
