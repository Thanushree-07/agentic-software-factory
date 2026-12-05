def prompt_number(prompt: str) -> float:
    """Prompt the user for a number, re‑asking until a valid float is entered.
    An empty line raises KeyboardInterrupt to abort.
    """
    while True:
        try:
            line = input(prompt)
        except EOFError:
            raise KeyboardInterrupt
        if line == "":
            raise KeyboardInterrupt
        try:
            return float(line)
        except ValueError:
            print("Invalid number, please try again.")


def prompt_operator() -> str:
    """Prompt the user for an operator (+ or -), re‑asking until valid.
    """
    while True:
        op = input("Enter operator (+ or -): ")
        if op in ("+", "-"):
            return op
        print("Invalid operator, please enter '+' or '-'.")


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def calculate(a: float, b: float, op: str) -> float:
    if op == "+":
        return add(a, b)
    if op == "-":
        return subtract(a, b)
    raise ValueError(f"Unsupported operator: {op}")


def main() -> None:
    try:
        a = prompt_number("Enter first number: ")
        b = prompt_number("Enter second number: ")
        op = prompt_operator()
        result = calculate(a, b, op)
        print(f"Result: {result}")
    except KeyboardInterrupt:
        print("\nOperation cancelled.")
    except Exception:
        print("An unexpected error occurred.")


if __name__ == "__main__":
    main()
