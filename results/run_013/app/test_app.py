import builtins
import pytest

from utils import (
    get_number,
    get_operation,
    calculate,
    display_result,
    main_loop,
    run,
)

# ---------- get_number tests ----------

def test_get_number_valid(monkeypatch):
    monkeypatch.setattr(builtins, "input", lambda _: "3.5")
    assert get_number("Enter: ") == 3.5


def test_get_number_invalid_then_valid(monkeypatch):
    inputs = iter(["abc", "4"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))
    assert get_number("Enter: ") == 4.0

# ---------- get_operation tests ----------

def test_get_operation_plus(monkeypatch):
    monkeypatch.setattr(builtins, "input", lambda _: "+")
    assert get_operation() == "+"


def test_get_operation_minus(monkeypatch):
    monkeypatch.setattr(builtins, "input", lambda _: "-")
    assert get_operation() == "-"


def test_get_operation_quit_lowercase(monkeypatch):
    monkeypatch.setattr(builtins, "input", lambda _: "q")
    assert get_operation() == "q"


def test_get_operation_quit_exit(monkeypatch):
    monkeypatch.setattr(builtins, "input", lambda _: "Exit")
    assert get_operation() == "q"


def test_get_operation_invalid_then_valid(monkeypatch):
    inputs = iter(["x", "+"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))
    assert get_operation() == "+"

# ---------- calculate tests ----------

def test_calculate_add():
    assert calculate(2, "+", 3) == 5


def test_calculate_subtract():
    assert calculate(5, "-", 2) == 3

# ---------- display_result test ----------

def test_display_result(capsys):
    display_result(2, "+", 3, 5)
    out, _ = capsys.readouterr()
    assert out.strip() == "Result: 2 + 3 = 5"

# ---------- main_loop test ----------

def test_main_loop_quit(monkeypatch, capsys):
    monkeypatch.setattr("utils.get_number", lambda prompt: 1.0)
    monkeypatch.setattr("utils.get_operation", lambda: "q")
    main_loop()
    out, _ = capsys.readouterr()
    assert "Goodbye!" in out

# ---------- run test ----------

def test_run(monkeypatch, capsys):
    called = False
    def dummy_main_loop():
        nonlocal called
        called = True
    monkeypatch.setattr("utils.main_loop", dummy_main_loop)
    run()
    out, _ = capsys.readouterr()
    assert "Welcome to the Simple Calculator!" in out
    assert called
