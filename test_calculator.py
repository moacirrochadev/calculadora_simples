"""Testes para calculator.py com diversas entradas numéricas e fluxo interativo."""
import subprocess
import sys
import unittest
from pathlib import Path

import calculator

ROOT = Path(__file__).resolve().parent


class TestAdd(unittest.TestCase):
    def test_positive_integers(self):
        self.assertEqual(calculator.add(2, 3), 5)

    def test_negative_and_positive(self):
        self.assertEqual(calculator.add(-5, 3), -2)

    def test_floats(self):
        self.assertAlmostEqual(calculator.add(1.5, 2.5), 4.0)

    def test_zero(self):
        self.assertEqual(calculator.add(0, 7), 7)
        self.assertEqual(calculator.add(7, 0), 7)


class TestSub(unittest.TestCase):
    def test_positive_result(self):
        self.assertEqual(calculator.sub(10, 4), 6)

    def test_negative_result(self):
        self.assertEqual(calculator.sub(3, 10), -7)

    def test_floats(self):
        self.assertAlmostEqual(calculator.sub(0.3, 0.1), 0.2)

    def test_equal_operands(self):
        self.assertEqual(calculator.sub(42, 42), 0)


class TestMul(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(calculator.mul(6, 7), 42)

    def test_by_zero(self):
        self.assertEqual(calculator.mul(100, 0), 0)

    def test_negative(self):
        self.assertEqual(calculator.mul(-3, 4), -12)
        self.assertEqual(calculator.mul(-2, -5), 10)

    def test_floats(self):
        self.assertAlmostEqual(calculator.mul(0.25, 4), 1.0)


class TestDiv(unittest.TestCase):
    def test_integer_division_python3(self):
        self.assertEqual(calculator.div(10, 2), 5.0)

    def test_float_result(self):
        self.assertAlmostEqual(calculator.div(1, 2), 0.5)

    def test_negative_operands(self):
        self.assertAlmostEqual(calculator.div(-10, 2), -5.0)
        self.assertAlmostEqual(calculator.div(10, -2), -5.0)

    def test_divisor_zero_returns_none(self):
        self.assertIsNone(calculator.div(5, 0))


class TestOperacoes(unittest.TestCase):
    def test_keys_match_portuguese_names(self):
        expected = {"adição", "subtração", "multiplicação", "divisão"}
        self.assertEqual(set(calculator.OPERACOES.keys()), expected)

    def test_each_operation_runs_with_sample_inputs(self):
        self.assertEqual(calculator.OPERACOES["adição"](2, 2), 4)
        self.assertEqual(calculator.OPERACOES["subtração"](2, 2), 0)
        self.assertEqual(calculator.OPERACOES["multiplicação"](2, 2), 4)
        self.assertEqual(calculator.OPERACOES["divisão"](2, 2), 1.0)


class TestInteractiveScript(unittest.TestCase):
    """Executa calculator.py como script com stdin simulado (várias sequências)."""

    def _run(self, stdin_text: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(ROOT / "calculator.py")],
            input=stdin_text,
            text=True,
            capture_output=True,
            cwd=str(ROOT),
            timeout=5,
        )

    def test_addition_then_exit(self):
        r = self._run("adição\n10\n3.5\nsaida\n")
        self.assertEqual(r.returncode, 0, msg=r.stderr)
        self.assertIn("13.5", r.stdout)
        self.assertIn("Até logo.", r.stdout)

    def test_invalid_operation_then_valid(self):
        r = self._run("xyz\nadição\n1\n1\nsaida\n")
        self.assertEqual(r.returncode, 0, msg=r.stderr)
        self.assertIn("Operação inválida", r.stdout)
        self.assertIn("2", r.stdout)

    def test_invalid_number_retries(self):
        r = self._run("subtração\nfoo\nsubtração\n-2\n4\nsaida\n")
        self.assertEqual(r.returncode, 0, msg=r.stderr)
        self.assertIn("Número inválido", r.stdout)
        self.assertIn("-6", r.stdout)

    def test_division_by_zero_message(self):
        r = self._run("divisão\n5\n0\nsaida\n")
        self.assertEqual(r.returncode, 0, msg=r.stderr)
        self.assertIn("divisão por zero", r.stdout)

    def test_multiplication(self):
        r = self._run("multiplicação\n-2\n3.5\nsaida\n")
        self.assertEqual(r.returncode, 0, msg=r.stderr)
        self.assertIn("-7.0", r.stdout)


if __name__ == "__main__":
    unittest.main()
