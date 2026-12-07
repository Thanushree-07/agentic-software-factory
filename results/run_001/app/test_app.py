import builtins
import sys
import pytest
from validator import parse_number, validate_operator
from calculator import compute
import main


def test_parse_number_valid_int():
    assert parse_number("5") == 5.0

def test_parse_number_valid_float():
    assert parse_number("3.14") == 3.14

def test_parse_number_invalid():
    with pytest.raises(ValueError) as exc:
        parse_number("abc")
    assert str(exc.value) == "Invalid number"


def test_validate_operator_plus():
    assert validate_operator("+") == "+"

def test_validate_operator_minus():
    assert validate_operator("-") == "-"

def test_validate_operator_invalid():
    with pytest.raises(ValueError) as exc:
        validate_operator("*")
    assert str(exc.value) == "Unsupported operator"


def test_compute_addition():
    assert compute(2.0, 3.0, "+") == 5.0

def test_compute_subtraction():
    assert compute(5.0, 2.0, "-") == 3.0


def test_run_successful(monkeypatch, capsys):
    # Mock get_user_input to provide valid data
    monkeypatch.setattr(main, "get_user_input", lambda: ("2", "3", "+"))
    # Ensure sys.exit is not called
    monkeypatch.setattr(main.sys, "exit", lambda code=0: None)
    main.run()
    captured = capsys.readouterr()
    assert "Result: 5.0" in captured.out


def test_run_invalid_number(monkeypatch, capsys):
    monkeypatch.setattr(main, "get_user_input", lambda: ("x", "1", "+"))
    # Replace sys.exit to raise SystemExit so we can capture code
    def fake_exit(code=0):
        raise SystemExit(code)
    monkeypatch.setattr(main.sys, "exit", fake_exit)
    with pytest.raises(SystemExit) as exc:
        main.run()
    captured = capsys.readouterr()
    assert "Invalid number" in captured.out
    assert exc.value.code == 1


def test_run_invalid_operator(monkeypatch, capsys):
    monkeypatch.setattr(main, "get_user_input", lambda: ("1", "2", "*") )
    def fake_exit(code=0):
        raise SystemExit(code)
    monkeypatch.setattr(main.sys, "exit", fake_exit)
    with pytest.raises(SystemExit) as exc:
        main.run()
    captured = capsys.readouterr()
    assert "Unsupported operator" in captured.out
    assert exc.value.code == 1
