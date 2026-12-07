def parse_number(text: str) -> float:
    """Convert text to float, raise ValueError if invalid."""
    try:
        return float(text)
    except Exception:
        raise ValueError("Invalid number")


def validate_operator(op: str) -> str:
    """Validate operator is '+' or '-', else raise ValueError."""
    if op in ('+', '-'):
        return op
    raise ValueError("Unsupported operator")
