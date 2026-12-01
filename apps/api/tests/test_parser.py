
import pytest

from app.modules.code_analysis.parser import analyze_python_file


def test_analyze_python_file():

    source_code = """
import os
from pathlib import Path

class Calculator:

    def add(self, a, b):
        return a + b

def multiply(x, y):
    return x * y
"""

    result = analyze_python_file(
        source_code,
        "sample.py"
    )

    assert result.file_path == "sample.py"
    assert result.total_functions == 2
    assert result.total_classes == 1

    function_names = [
        function.name for function in result.functions
    ]

    assert "add" in function_names
    assert "multiply" in function_names

    assert len(result.imports) == 2


def test_invalid_python_code():

    source_code = "def broken(:"

    with pytest.raises(ValueError):
        analyze_python_file(
            source_code,
            "broken.py"
        )
