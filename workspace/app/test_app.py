import builtins
import io
import sys
import pytest

from calculator import get_number, get_operation, calculate, display_result, ask_continue, main

# Helper to patch input with a sequence of responses
class InputMock:
    def __init__(self, responses):
        self.responses = iter(responses)
    def __call__(self, *args, **kwargs):
        return next(self.responses)

# Helper to capture stdout
class CaptureStdout:
    def __enter__(self):
        self._stdout = sys.stdout
        sys.stdout = self._stringio = io.StringIO()
        return self._stringio
    def __exit__(self, exc_type, exc, tb):
        sys.stdout = self._stdout

# Test get_number with valid input

def test_get_number_valid(monkeypatch):
    monkeypatch.setattr(builtins, 'input', lambda _: '3.5')
    assert get_number('Enter: ') == 3.5

# Test get_number with invalid then valid

def test_get_number_invalid_then_valid(monkeypatch):
    monkeypatch.setattr(builtins, 'input', InputMock(['abc', '4']))
    with CaptureStdout() as out:
        result = get_number('Enter: ')
    assert result == 4.0
    assert 'Invalid number' in out.getvalue()

# Test get_operation valid '+'

def test_get_operation_plus(monkeypatch):
    monkeypatch.setattr(builtins, 'input', lambda _: '+')
    assert get_operation() == '+'

# Test get_operation valid '-'

def test_get_operation_minus(monkeypatch):
    monkeypatch.setattr(builtins, 'input', lambda _: '-')
    assert get_operation() == '-'

# Test get_operation invalid then valid

def test_get_operation_invalid_then_valid(monkeypatch):
    monkeypatch.setattr(builtins, 'input', InputMock(['x', '+']))
    with CaptureStdout() as out:
        op = get_operation()
    assert op == '+'
    assert 'Invalid operation' in out.getvalue()

# Test calculate addition

def test_calculate_add():
    assert calculate(2, 3, '+') == 5

# Test calculate subtraction

def test_calculate_subtract():
    assert calculate(5, 2, '-') == 3

# Test display_result

def test_display_result(monkeypatch):
    with CaptureStdout() as out:
        display_result(7.5)
    assert out.getvalue() == 'Result: 7.5\n'

# Test ask_continue yes

def test_ask_continue_yes(monkeypatch):
    monkeypatch.setattr(builtins, 'input', lambda _: 'y')
    assert ask_continue() is True

# Test ask_continue no

def test_ask_continue_no(monkeypatch):
    monkeypatch.setattr(builtins, 'input', lambda _: 'N')
    assert ask_continue() is False

# Test ask_continue invalid then yes

def test_ask_continue_invalid_then_yes(monkeypatch):
    monkeypatch.setattr(builtins, 'input', InputMock(['maybe', 'Y']))
    with CaptureStdout() as out:
        result = ask_continue()
    assert result is True
    assert "Please enter 'y' or 'n'" in out.getvalue()

# Test main loop single calculation

def test_main_single_calculation(monkeypatch):
    monkeypatch.setattr(builtins, 'input', InputMock(['1', '2', '+', 'n']))
    with CaptureStdout() as out:
        main()
    output = out.getvalue()
    assert 'Result: 3.0' in output
    # Prompt not printed due to mocked input

# Test main loop two calculations

def test_main_two_calculations(monkeypatch):
    monkeypatch.setattr(builtins, 'input', InputMock(['1', '2', '+', 'y', '3', '4', '-', 'n']))
    with CaptureStdout() as out:
        main()
    output = out.getvalue()
    assert output.count('Result:') == 2
    assert 'Result: 3.0' in output
    assert 'Result: -1.0' in output
