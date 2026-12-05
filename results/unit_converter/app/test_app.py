import builtins
import pytest
from utils import (
    get_positive_float,
    convert_km_to_miles,
    convert_kg_to_pounds,
    format_result,
    display_results,
    ask_continue,
)

# Helper to monkeypatch input
def _set_input(monkeypatch, responses):
    it = iter(responses)
    monkeypatch.setattr(builtins, "input", lambda _: next(it))

def test_get_positive_float_valid(monkeypatch):
    _set_input(monkeypatch, ["12.5"])
    assert get_positive_float("prompt") == 12.5

def test_get_positive_float_invalid_non_numeric(monkeypatch):
    _set_input(monkeypatch, ["abc"])
    with pytest.raises(ValueError) as exc:
        get_positive_float("prompt")
    assert "not a number" in str(exc.value)

def test_get_positive_float_invalid_non_positive(monkeypatch):
    _set_input(monkeypatch, ["-3"])
    with pytest.raises(ValueError) as exc:
        get_positive_float("prompt")
    assert "must be greater than zero" in str(exc.value)

def test_convert_km_to_miles_positive():
    assert convert_km_to_miles(1) == pytest.approx(0.621371)

def test_convert_km_to_miles_invalid():
    with pytest.raises(ValueError) as exc:
        convert_km_to_miles(0)
    assert "Kilometers must be a positive number" in str(exc.value)

def test_convert_kg_to_pounds_positive():
    assert convert_kg_to_pounds(1) == pytest.approx(2.20462)

def test_convert_kg_to_pounds_invalid():
    with pytest.raises(ValueError) as exc:
        convert_kg_to_pounds(-1)
    assert "Kilograms must be a positive number" in str(exc.value)

def test_format_result():
    assert format_result(1.2345) == "1.23"
    assert format_result(1.235) == "1.24"

def test_display_results(capsys):
    display_results(0.621371, 2.20462)
    captured = capsys.readouterr().out.strip().splitlines()
    assert captured[0] == f"Miles: {format_result(0.621371)}"
    assert captured[1] == f"Pounds: {format_result(2.20462)}"

def test_ask_continue_yes(monkeypatch):
    _set_input(monkeypatch, ["y"])
    assert ask_continue() is True

def test_ask_continue_no(monkeypatch):
    _set_input(monkeypatch, ["n"])
    assert ask_continue() is False

def test_ask_continue_repeat(monkeypatch):
    _set_input(monkeypatch, ["maybe", "Y"])
    assert ask_continue() is True
