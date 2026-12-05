import builtins
import pytest
from calculator import add, subtract, calculate, prompt_number, prompt_operator, main


def test_addition():
    assert add(2, 3) == 5
    assert add(-1.5, 2.5) == 1.0


def test_subtraction():
    assert subtract(5, 2) == 3
    assert subtract(2.5, 5.0) == -2.5


def test_calculate_operations():
    assert calculate(1.5, 2.5, "+") == 4.0
    assert calculate(10, 4, "-") == 6


def test_calculate_invalid_operator():
    with pytest.raises(ValueError) as exc:
        calculate(1, 2, "*")
    assert "Unsupported operator" in str(exc.value)


def test_prompt_number_invalid_then_valid(monkeypatch, capsys):
    inputs = iter(["abc", "2"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))
    result = prompt_number("Enter: ")
    captured = capsys.readouterr()
    assert "Invalid number" in captured.out
    assert result == 2.0


def test_prompt_number_empty_raises(monkeypatch):
    monkeypatch.setattr(builtins, "input", lambda _: "")
    with pytest.raises(KeyboardInterrupt):
        prompt_number("Enter: ")


def test_prompt_operator_invalid_then_valid(monkeypatch, capsys):
    inputs = iter(["x", "-"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))
    op = prompt_operator()
    captured = capsys.readouterr()
    assert "Invalid operator" in captured.out
    assert op == "-"


def test_main_success(monkeypatch, capsys):
    inputs = iter(["1", "2", "+"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))
    main()
    out = capsys.readouterr().out
    assert "Result: 3" in out


def test_main_cancel(monkeypatch, capsys):
    monkeypatch.setattr(builtins, "input", lambda _: "")
    main()
    out = capsys.readouterr().out
    assert "Operation cancelled" in out
