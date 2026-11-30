# calculator.py
"""Basic calculator logic."""

from __future__ import annotations

# Parsing and validation

def parse_number(s: str) -> float:
    try:
        return float(s)
    except ValueError:
        raise ValueError(f"Invalid number: {s}")


def validate_operation(op: str) -> str:
    if op not in {"+", "-", "*", "/"}:
        raise ValueError(f"Unsupported operation: {op}")
    return op

# Calculation

def calculate(a: float, b: float, op: str):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        return "Infinity" if b == 0 else a / b
    raise ValueError(f"Unsupported operation: {op}")

# Result formatting

def format_result(result):
    return result if isinstance(result, str) else f"{result:g}"

# User interaction

def run_calculator() -> None:
    try:
        a = parse_number(input("Enter first number: "))
        b = parse_number(input("Enter second number: "))
        op = validate_operation(input("Enter operation (+ - * /): "))
        res = calculate(a, b, op)
        print(f"Result: {format_result(res)}")
    except Exception as e:
        print(e)

# Entry point

def main() -> None:
    run_calculator()

if __name__ == "__main__":
    main()
