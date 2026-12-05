def calculate(a: float, b: float, op: str) -> float:
    """Perform addition or subtraction.
    Args:
        a: First operand.
        b: Second operand.
        op: 'add' or 'sub'.
    Returns:
        The result as a float.
    Raises:
        ValueError: If op is not 'add' or 'sub'.
    """
    if op == "add":
        return a + b
    if op == "sub":
        return a - b
    raise ValueError(f"Unsupported operation: {op}")
