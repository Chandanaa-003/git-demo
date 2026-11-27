"""Unit tests for calculator.py."""

import unittest

from calculator import add, calculate, divide, evaluate_expression, multiply, subtract


class TestCalculator(unittest.TestCase):
    def test_basic_operations(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(subtract(10, 4), 6)
        self.assertEqual(multiply(3, 7), 21)
        self.assertEqual(divide(8, 2), 4)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(5, 0)

    def test_calculate_dispatch(self):
        self.assertEqual(calculate(6, "+", 4), 10)
        self.assertEqual(calculate(6, "-", 4), 2)
        self.assertEqual(calculate(6, "*", 4), 24)
        self.assertEqual(calculate(6, "/", 4), 1.5)

    def test_invalid_operator(self):
        with self.assertRaises(ValueError):
            calculate(6, "^", 2)

    def test_evaluate_expression(self):
        self.assertEqual(evaluate_expression("12 + 8"), "20")
        self.assertEqual(evaluate_expression("7 / 2"), "3.5")

    def test_invalid_expression_format(self):
        with self.assertRaises(ValueError):
            evaluate_expression("12+8")
        with self.assertRaises(ValueError):
            evaluate_expression("abc + 2")


if __name__ == "__main__":
    unittest.main()
