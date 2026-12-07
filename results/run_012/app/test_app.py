import builtins
import sys
import types
import pytest

import utils

# Helper to replace input with a sequence of values

def make_input_sequence(seq):
    def input_mock(prompt=""):
        return seq.pop(0)
    return input_mock

# Test get_number with valid input after invalid

def test_get_number_valid(monkeypatch, capsys):
    seq = ['abc', '5.5']
    monkeypatch.setattr(builtins, 'input', make_input_sequence(seq))
    result = utils.get_number("Enter number: ")
    assert result == 5.5
    out, err = capsys.readouterr()
    assert "Invalid number, try again." in out

# Test get_operation with valid input after invalid

def test_get_operation_valid(monkeypatch, capsys):
    seq = ['x', '+']
    monkeypatch.setattr(builtins, 'input', make_input_sequence(seq))
    result = utils.get_operation()
    assert result == '+'
    out, err = capsys.readouterr()
    assert "Invalid operation, choose + or -." in out

# Test calculate

def test_calculate():
    assert utils.calculate(3, 4, '+') == 7
    assert utils.calculate(10, 2, '-') == 8

# Test display_result

def test_display_result(capsys):
    utils.display_result(42)
    out, err = capsys.readouterr()
    assert out.strip() == "Result: 42"

# Test main_loop with one calculation and exit

def test_main_loop(monkeypatch, capsys):
    # Sequence: a, b, op, cont
    seq = ['1', '2', '+', 'n']
    monkeypatch.setattr(builtins, 'input', make_input_sequence(seq))
    # Patch exit_program to avoid sys.exit
    monkeypatch.setattr(utils, 'exit_program', lambda: None)
    utils.main_loop()
    # Check history
    assert utils.history == [{'a': 1.0, 'b': 2.0, 'op': '+', 'result': 3.0}]
    out, err = capsys.readouterr()
    assert "Result: 3.0" in out
    assert "Good‑bye!" not in out  # exit_program was patched

# Test exit_program prints and calls sys.exit

def test_exit_program(monkeypatch, capsys):
    called = False
    def fake_exit():
        nonlocal called
        called = True
    monkeypatch.setattr(sys, 'exit', fake_exit)
    utils.exit_program()
    out, err = capsys.readouterr()
    assert "Good‑bye!" in out
    assert called
