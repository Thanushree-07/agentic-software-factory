import builtins
import pytest
from calculator import calculate
from ui import prompt_number, prompt_operation, show_result, show_error


def test_calculate_add():
    assert calculate(2, 3, "add") == 5


def test_calculate_sub():
    assert calculate(5, 2, "sub") == 3


def test_calculate_invalid_op():
    with pytest.raises(ValueError) as exc:
        calculate(1, 2, "mul")
    assert "Unsupported operation" in str(exc.value)


def test_prompt_number_valid(monkeypatch):
    monkeypatch.setattr(builtins, "input", lambda _: "3.14")
    assert prompt_number("Enter") == 3.14


def test_prompt_number_invalid_then_valid(monkeypatch, capsys):
    inputs = iter(["abc", "2"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))
    result = prompt_number("Enter")
    captured = capsys.readouterr()
    assert "Error: Invalid number" in captured.out
    assert result == 2.0

@pytest.mark.parametrize("user_input,expected", [
    ("1", "add"),
    ("2", "sub"),
    ("add", "add"),
    ("sub", "sub"),
    ("ADD", "add"),
    ("SuB", "sub"),
])
def test_prompt_operation_valid(monkeypatch, user_input, expected):
    monkeypatch.setattr(builtins, "input", lambda _: user_input)
    # suppress printed menu
    assert prompt_operation() == expected


def test_prompt_operation_invalid_then_valid(monkeypatch, capsys):
    inputs = iter(["x", "1"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))
    result = prompt_operation()
    captured = capsys.readouterr()
    assert "Error: Invalid selection" in captured.out
    assert result == "add"

def test_show_result(capsys):
    show_result(42)
    captured = capsys.readouterr()
    assert captured.out.strip() == "Result: 42"

def test_show_error(capsys):
    show_error("something went wrong")
    captured = capsys.readouterr()
    assert captured.out.strip() == "Error: something went wrong"
