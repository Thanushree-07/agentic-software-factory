import builtins
import pytest
from main import prompt_sentence, display_count, run_loop
from processor import clean_input, split_tokens, count_words


def test_clean_input_trims():
    assert clean_input("  hello world  ") == "hello world"


def test_clean_input_type_error():
    with pytest.raises(TypeError):
        clean_input(123)


def test_split_tokens_basic():
    s = "one\ttwo  three\nfour"
    assert split_tokens(s) == ["one", "two", "three", "four"]


def test_split_tokens_empty():
    assert split_tokens("") == []


def test_count_words_basic():
    tokens = ["a", "b", "c"]
    assert count_words(tokens) == 3


def test_count_words_type_error():
    with pytest.raises(TypeError):
        count_words("not a list")


def test_display_count_output(capsys):
    display_count(5)
    captured = capsys.readouterr()
    assert captured.out.strip() == "Word count: 5"


def test_display_count_invalid():
    with pytest.raises(ValueError):
        display_count(-1)
    with pytest.raises(ValueError):
        display_count("3")


def test_prompt_sentence(monkeypatch):
    monkeypatch.setattr(builtins, "input", lambda _: "test input")
    assert prompt_sentence() == "test input"


def test_run_loop_single_iteration(monkeypatch, capsys):
    inputs = iter([" hello   world ", "n"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))
    run_loop()
    out = capsys.readouterr().out
    # Should contain cleaned count of 2 words
    assert "Word count: 2" in out
