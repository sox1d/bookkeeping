import io
import runpy
import unittest
from contextlib import redirect_stdout
from decimal import localcontext
from pathlib import Path


class TestMuller(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        output = io.StringIO()
        with localcontext(), redirect_stdout(output):
            cls.values = runpy.run_path(str(Path(__file__).with_name("Muller.py")))
        cls.text = output.getvalue()

    def test_fraction_x30(self):
        self.assertIn("Fraction: 4.9999995578522585", self.text)

    def test_decimal_x30(self):
        self.assertIn("Decimal: 4.9999995578522585", self.text)

    def test_decimal_x29(self):
        self.assertAlmostEqual(float(self.values["x0"]), 4.999999263087206, places=14)


if __name__ == "__main__":
    unittest.main()
