# utils.py

"""Utility functions for the word counter application.

All functions are pure and perform minimal validation as specified in the
design.  They raise ``TypeError`` with the exact messages required.
"""

import string


def get_input() -> str:
    """Prompt the user and return the raw input.

    If the user sends EOF (Ctrl-D / Ctrl-Z), an empty string is returned.
    """
    try:
        return input("Enter a sentence: ")
    except EOFError:
        return ""


def trim_input(text: str) -> str:
    """Remove leading and trailing whitespace from ``text``.

    Raises ``TypeError`` if ``text`` is not a string.
    """
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")
    return text.strip()


def split_words(text: str) -> list[str]:
    """Split ``text`` on any whitespace sequence.

    Consecutive whitespace characters are treated as a single separator.
    If ``text`` is empty after trimming, an empty list is returned.
    """
    if text == "":
        return []
    return text.split()


def clean_word(word: str) -> str:
    """Strip leading and trailing punctuation from ``word``.

    Punctuation characters are those defined in ``string.punctuation``.
    Raises ``TypeError`` if ``word`` is not a string.
    """
    if not isinstance(word, str):
        raise TypeError("Word must be a string.")
    return word.strip(string.punctuation)


def count_words(words: list[str]) -> int:
    """Count the number of cleaned words.

    Hyphenated compounds are kept as a single word because ``split_words``
    does not split on hyphens.
    Raises ``TypeError`` if ``words`` is not a list.
    """
    if not isinstance(words, list):
        raise TypeError("Words must be a list.")
    count = 0
    for w in words:
        cleaned = clean_word(w)
        if cleaned:
            count += 1
    return count


def display_count(count: int) -> None:
    """Print the word count in a user‑friendly format.

    Raises ``TypeError`` if ``count`` is not an integer.
    """
    if not isinstance(count, int):
        raise TypeError("Count must be an integer.")
    print(f"Word count: {count}")
