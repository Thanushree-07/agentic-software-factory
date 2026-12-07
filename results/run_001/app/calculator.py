def compute(a: float, b: float, op: str) -> float:
    """Perform addition or subtraction based on op.
    Assumes op is validated ('+' or '-').
    """
    if op == '+':
        return a + b
    # op must be '-'
    return a - b
