def clean_input(text: str) -> str:
    """Trim leading and trailing whitespace from *text*.

    Raises:
        TypeError: If *text* is not a string.
    """
    if not isinstance(text, str):
        raise TypeError("clean_input expects a string")
    return text.strip()


def split_tokens(cleaned: str) -> list[str]:
    """Split *cleaned* on any whitespace and return non‑empty tokens.

    If *cleaned* is empty, returns an empty list.
    """
    if not cleaned:
        return []
    # str.split() already skips consecutive whitespace and removes empties
    return cleaned.split()


def count_words(tokens: list[str]) -> int:
    """Return the number of tokens.

    Raises:
        TypeError: If *tokens* is not a list.
    """
    if not isinstance(tokens, list):
        raise TypeError("count_words expects a list of strings")
    return len(tokens)
