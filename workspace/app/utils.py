def get_number(prompt):
    try:
        value = input(prompt)
        return float(value)
    except ValueError:
        print("Invalid number, try again.")
        return None


def get_operation():
    op = input("Enter operation (+ or -): ").strip()
    if op in ('+', '-'):
        return op
    print("Invalid operation, try again.")
    return None


def calculate(a, b, op):
    return a + b if op == '+' else a - b


def format_result(a, op, b, res):
    fmt = lambda x: ('{0:.10g}'.format(x)).rstrip('.')
    return f"Result: {fmt(a)} {op} {fmt(b)} = {fmt(res)}"


def main_loop():
    while True:
        a = None
        while a is None:
            a = get_number("Enter first number: ")
        b = None
        while b is None:
            b = get_number("Enter second number: ")
        op = None
        while op is None:
            op = get_operation()
        res = calculate(a, b, op)
        print(format_result(a, op, b, res))
        cont = input("Continue? (y/n): ").strip().lower()
        if cont in ('n', 'q', 'exit'):
            break


def run():
    main_loop()
