import os
import subprocess
import sys
import unittest
from pathlib import Path


def calculate(amount, rate, years, months, extra=""):
    folder = Path(__file__).resolve().parent
    env = os.environ.copy()
    env["MPLBACKEND"] = "Agg"
    env["PYTHONIOENCODING"] = "utf-8"
    data = f"{amount}\n{rate}\n{years} {months}\n{extra}"
    result = subprocess.run(
        [sys.executable, str(folder / "mortgage.py")],
        input=data,
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=folder,
        env=env,
        timeout=30,
        check=True,
    )
    return result.stdout


class TestMortgage(unittest.TestCase):
    def test_zero_rate(self):
        output = calculate(120000, 0, 1, 0)
        self.assertIn("Ежемесячный платёж: 10000.00 руб.", output)
        self.assertIn("Переплата: 0.00 руб.", output)

    def test_twelve_percent(self):
        output = calculate(120000, 12, 1, 0)
        self.assertIn("Ежемесячный платёж: 10661.85 руб.", output)
        self.assertIn("Переплата: 7942.26 руб.", output)

    def test_six_months(self):
        output = calculate(120000, 0, 0, 6, extra="120000\n0\n1 0\n")
        payment = [line for line in output.splitlines() if line.startswith("Ежемесячный платёж:")][0]
        self.assertEqual(payment, "Ежемесячный платёж: 20000.00 руб.")
        self.assertIn("Переплата: 0.00 руб.", output)


if __name__ == "__main__":
    unittest.main()
