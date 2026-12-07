# word_counter.py

"""Entry point for the word‑counting utility.

The script prompts the user for a sentence, processes it using the helper
functions defined in :mod:`utils`, and displays the word count.
"""

import sys
from utils import (
    get_input,
    trim_input,
    split_words,
    count_words,
    display_count,
)


def main() -> None:
    try:
        raw = get_input()
        trimmed = trim_input(raw)
        words_raw = split_words(trimmed)
        # ``count_words`` internally cleans each word.
        total = count_words(words_raw)
        display_count(total)
    except TypeError as exc:
        # Any validation error from the utilities.
        print(exc)
        sys.exit(1)
    except UnicodeDecodeError:
        # ``input`` failed to decode the incoming data.
        print("Input must be a string.")
        sys.exit(1)


if __name__ == "__main__":
    main()
