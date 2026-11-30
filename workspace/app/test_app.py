import builtins
import pytest

from calculator import (
    parse_number,
    validate_operation,
    calculate,
    format_result,
    run_calculator,
    main,
)

# ---------- parse_number ----------

def test_parse_number_valid():
    assert parse_number("3") == 3.0
    assert parse_number("-2.5") == -2.5
    assert parse_number("0.001") == 0.001


def test_parse_number_invalid():
    with pytest.raises(ValueError) as exc:
        parse_number("abc")
    assert str(exc.value) == "Invalid number: abc"

# ---------- validate_operation ----------

def test_validate_operation_valid():
    for op in "+-*/":
        assert validate_operation(op) == op


def test_validate_operation_invalid():
    with pytest.raises(ValueError) as exc:
        validate_operation("x")
    assert str(exc.value) == "Unsupported operation: x"

# ---------- calculate ----------

def test_calculate_add():
    assert calculate(2, 3, "+") == 5


def test_calculate_div_zero():
    assert calculate(5, 0, "/") == "Infinity"


def test_calculate_div():
    assert calculate(10, 2, "/") == 5.0

# ---------- format_result ----------

def test_format_result_float():
    assert format_result(2.0) == "2"
    assert format_result(2.5000) == "2.5"
    assert format_result(0.0001) == "0.0001"


def test_format_result_str():
    assert format_result("Error") == "Error"

# ---------- run_calculator helper ----------

def run_calculator_with_inputs(monkeypatch, inputs):
    it = iter(inputs)
    monkeypatch.setattr(builtins, "input", lambda _: next(it))
    captured = []
    monkeypatch.setattr(builtins, "print", lambda *args, **kwargs: captured.append(" ".join(map(str, args))))
    run_calculator()
    return captured

# ---------- run_calculator tests ----------

def test_run_calculator_add(monkeypatch):
    inputs = ["2", "3", "+"]
    captured = run_calculator_with_inputs(monkeypatch, inputs)
    assert "Result: 5" in captured[0]


def test_run_calculator_div_zero(monkeypatch):
    inputs = ["5", "0", "/"]
    captured = run_calculator_with_inputs(monkeypatch, inputs)
    assert "Result: Infinity" in captured[0]


def test_run_calculator_invalid_number(monkeypatch):
    inputs = ["abc", "1", "+"]
    captured = run_calculator_with_inputs(monkeypatch, inputs)
    assert "Invalid number: abc" in captured[0]


def test_run_calculator_invalid_operation(monkeypatch):
    inputs = ["1", "2", "x"]
    captured = run_calculator_with_inputs(monkeypatch, inputs)
    assert "Unsupported operation: x" in captured[0]

# ---------- main ----------

def test_main_calls_run_calculator(monkeypatch):
    called = False
    def fake_run():
        nonlocal called
        called = True
    monkeypatch.setattr("calculator.run_calculator", fake_run)
    main()
    assert called
