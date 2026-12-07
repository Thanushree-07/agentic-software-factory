import sys
import builtins
import importlib
import pytest

from utils import (
    parse_args,
    c_to_f,
    f_to_c,
    format_result,
)


def test_parse_args_valid():
    value, unit = parse_args(["25", "c"])
    assert value == 25.0
    assert unit == "C"
    value, unit = parse_args(["-10.5", "F"])
    assert value == -10.5
    assert unit == "F"


def test_parse_args_invalid_count():
    with pytest.raises(ValueError) as exc:
        parse_args(["25"])
    assert "exactly two arguments" in str(exc.value)


def test_parse_args_invalid_number():
    with pytest.raises(ValueError) as exc:
        parse_args(["abc", "C"])
    assert "temperature value must be a number" in str(exc.value)


def test_parse_args_invalid_unit():
    with pytest.raises(ValueError) as exc:
        parse_args(["25", "X"])
    assert "unit must be 'C' or 'F'" in str(exc.value)


def test_c_to_f():
    assert c_to_f(0) == 32.0
    assert c_to_f(100) == 212.0
    assert c_to_f(25.123) == round(25.123 * 9 / 5 + 32, 2)


def test_f_to_c():
    assert f_to_c(32) == 0.0
    assert f_to_c(212) == 100.0
    assert f_to_c(77) == round((77 - 32) * 5 / 9, 2)


def test_format_result_int_values():
    # both original and converted are integers
    result = format_result(25.0, "C", 77.0, "F")
    assert result == "25 C = 77 F"


def test_format_result_float_values():
    # original is float, converted is float with decimals
    result = format_result(25.5, "C", 77.9, "F")
    assert result == "25.5 C = 77.9 F"


def test_temperature_converter_main_success(monkeypatch, capsys):
    # Import the module; relative import will raise ImportError if package context is missing
    tc = importlib.import_module("temperature_converter")
    monkeypatch.setattr(sys, "argv", ["temperature_converter.py", "0", "C"])
    tc.main()
    captured = capsys.readouterr()
    assert captured.out.strip() == "0 C = 32 F"


def test_temperature_converter_main_invalid(monkeypatch, capsys):
    tc = importlib.import_module("temperature_converter")
    monkeypatch.setattr(sys, "argv", ["temperature_converter.py", "abc", "C"])
    with pytest.raises(SystemExit) as exc:
        tc.main()
    assert exc.value.code == 1
    captured = capsys.readouterr()
    assert "temperature value must be a number" in captured.err
