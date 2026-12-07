# utils.py
"""Utility functions for the basic calculator.

This module implements the functions described in the design specification.
"""

import sys

# Global history list
history = []


def get_number(prompt: str) -> float:
    """Prompt the user for a number and return it as a float.

    Repeats until a valid float is entered.
    """
    while True:
        try:
            value = input(prompt)
            return float(value)
        except ValueError:
            print("Invalid number, try again.")


def get_operation() -> str:
    """Ask the user to choose an operation (+ or -).

    Repeats until a valid operation is entered.
    """
    while True:
        op = input("Enter operation (+ or -): ")
        if op in {"+", "-"}:
            return op
        print("Invalid operation, choose + or -.")


def calculate(a: float, b: float, op: str) -> float:
    """Return the result of applying op to a and b.

    op is guaranteed to be '+' or '-'.
    """
    return a + b if op == "+" else a - b


def display_result(result: float) -> None:
    """Print the calculation result."""
    print(f"Result: {result}")


def main_loop() -> None:
    """Main interactive loop of the calculator.

    Performs calculations repeatedly until the user chooses to exit.
    """
    while True:
        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")
        op = get_operation()
        result = calculate(a, b, op)
        display_result(result)
        # Store in history
        history.append({"a": a, "b": b, "op": op, "result": result})
        cont = input("Perform another calculation? (y/n) or type 'q'/'exit' to quit: ")
        if cont.lower() in {"q", "exit", "n", "no"}:
            break
    exit_program()


def exit_program() -> None:
    """Print a goodbye message and terminate the program."""
    print("Good‑bye!")
    sys.exit()
