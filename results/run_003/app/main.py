import sys
from processor import clean_input, split_tokens, count_words


def prompt_sentence() -> str:
    """Prompt the user and return the raw input string."""
    try:
        return input("Enter a sentence: ")
    except EOFError:
        # In case of EOF, treat as empty string
        return ""


def display_count(count: int) -> None:
    """Print the word count.

    Raises:
        ValueError: If *count* is negative or not an int.
    """
    if not isinstance(count, int) or count < 0:
        raise ValueError("count must be a non‑negative integer")
    print(f"Word count: {count}")


def run_loop() -> None:
    """Run the word‑count interaction loop, repeating on user request."""
    while True:
        raw = prompt_sentence()
        cleaned = clean_input(raw)
        tokens = split_tokens(cleaned)
        cnt = count_words(tokens)
        display_count(cnt)
        # Ask to repeat
        try:
            again = input("Again? (y/n): ")
        except EOFError:
            break
        if not again or again.strip().lower() != "y":
            break


if __name__ == "__main__":
    run_loop()
