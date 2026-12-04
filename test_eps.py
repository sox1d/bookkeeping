import io
import runpy
import unittest
from contextlib import redirect_stdout
from decimal import localcontext
from pathlib import Path
from unittest.mock import patch


def calculate(precision):
    output = io.StringIO()
    with localcontext(), redirect_stdout(output):
        with patch("builtins.input", return_value=str(precision)):
            runpy.run_path(str(Path(__file__).with_name("eps.py")))
    return output.getvalue().splitlines()


class TestEpsilon(unittest.TestCase):
    def test_precision_one(self):
        self.assertEqual(calculate(1), ["1", "10^-0"])

    def test_precision_28(self):
        self.assertEqual(calculate(28), ["1E-27", "10^-27"])

    def test_negative_precision(self):
        self.assertEqual(calculate(-4), ["0.001", "10^-3"])


if __name__ == "__main__":
    unittest.main()
