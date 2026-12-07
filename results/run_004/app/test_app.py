import io
import sys
import pytest
from main import main

def run_main_with_input(input_str: str):
    """Helper to run main() with given stdin input and capture stdout."""
    original_stdin = sys.stdin
    original_stdout = sys.stdout
    try:
        sys.stdin = io.StringIO(input_str)
        captured_stdout = io.StringIO()
        sys.stdout = captured_stdout
        main()
        return captured_stdout.getvalue()
    finally:
        sys.stdin = original_stdin
        sys.stdout = original_stdout

def test_main_with_description():
    input_data = "My app helps users track tasks.\n\n"
    output = run_main_with_input(input_data)
    assert "Sure! Could you give me a short description" in output
    assert "Thank you! Your description has been captured." in output

def test_main_without_description():
    input_data = "\n"
    output = run_main_with_input(input_data)
    assert "Sure! Could you give me a short description" in output
    assert "No description entered." in output
