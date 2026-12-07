import builtins
import io
import sys
import pytest

from utils import (
    get_input,
    trim_input,
    split_words,
    clean_word,
    count_words,
    display_count,
)

# ---------- trim_input ----------

def test_trim_input_basic():
    assert trim_input("  hello  ") == "hello"


def test_trim_input_non_string():
    with pytest.raises(TypeError, match="Input must be a string."):
        trim_input(123)

# ---------- split_words ----------

def test_split_words_basic():
    assert split_words("hello world") == ["hello", "world"]


def test_split_words_multiple_spaces():
    assert split_words("  hello   world  ") == ["hello", "world"]


def test_split_words_empty():
    assert split_words("") == []

# ---------- clean_word ----------

def test_clean_word_punctuation():
    assert clean_word("hello,") == "hello"
    assert clean_word("...hello...") == "hello"


def test_clean_word_non_string():
    with pytest.raises(TypeError, match="Word must be a string."):
        clean_word(123)

# ---------- count_words ----------

def test_count_words_basic():
    words = ["hello,", "world!"]
    assert count_words(words) == 2


def test_count_words_empty_and_hyphen():
    words = ["well-known", "", "world"]
    assert count_words(words) == 2


def test_count_words_non_list():
    with pytest.raises(TypeError, match="Words must be a list."):
        count_words("not a list")

# ---------- display_count ----------

def test_display_count_output(capsys):
    display_count(5)
    captured = capsys.readouterr()
    assert captured.out == "Word count: 5\n"


def test_display_count_non_int():
    with pytest.raises(TypeError, match="Count must be an integer."):
        display_count("five")

# ---------- get_input ----------

def test_get_input(monkeypatch):
    monkeypatch.setattr(builtins, "input", lambda _: "test sentence")
    assert get_input() == "test sentence"


def test_get_input_eof(monkeypatch):
    def eof(_):
        raise EOFError
    monkeypatch.setattr(builtins, "input", eof)
    assert get_input() == ""
