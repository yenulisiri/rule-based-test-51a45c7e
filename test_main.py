import unittest
from unittest.mock import patch, MagicMock
from main import Calculator, CalculatorUI  # Import ALL classes from main.py

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_functionality(self):
        result = self.calculator.add(5, 3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.result, 8)

    def test_subtract_functionality(self):
        result = self.calculator.subtract(10, 4)
        self.assertEqual(result, 6)
        self.assertEqual(self.calculator.result, 6)

    def test_multiply_functionality(self):
        result = self.calculator.multiply(7, 8)
        self.assertEqual(result, 56)
        self.assertEqual(self.calculator.result, 56)

    def test_divide_functionality(self):
        result = self.calculator.divide(15, 3)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.result, 5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calculator.divide(10, 0)

    def test_decimal_number_operations(self):
        result = self.calculator.add(2.5, 3.7)
        self.assertEqual(result, 6.2)
        self.assertEqual(self.calculator.result, 6.2)

    def test_large_number_calculations(self):
        result = self.calculator.add(999999, 1)
        self.assertEqual(result, 1000000)
        self.assertEqual(self.calculator.result, 1000000)

    def test_clear_function(self):
        self.calculator.add(5, 5)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_negative_number_handling(self):
        result = self.calculator.add(-5, 3)
        self.assertEqual(result, -2)
        self.assertEqual(self.calculator.result, -2)
    
    def test_get_result(self):
        self.calculator.add(2, 3)
        self.assertEqual(self.calculator.getResult(), 5.0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('builtins.print')
    def test_ui_addition(self, mock_print, mock_input):
        self.ui.start()
        calls = [call.startswith("=== Welcome to Calculator ==="),
                call.startswith("--- Calculator Menu ---"),
                call.startswith("Enter your choice (1-6): "),
                call.startswith("Enter first number: "),
                call.startswith("Enter second number: "),
                call.startswith("5.0 + 3.0 = 8.0"),
                call.startswith("Thank you for using Calculator!")]
        mock_print.assert_any_call("=== Welcome to Calculator ===")

    @patch('builtins.input', side_effect=['2', '10', '4', '6'])
    @patch('builtins.print')
    def test_ui_subtraction(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("10.0 - 4.0 = 6.0")

    @patch('builtins.input', side_effect=['3', '7', '8', '6'])
    @patch('builtins.print')
    def test_ui_multiplication(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("7.0 * 8.0 = 56.0")

    @patch('builtins.input', side_effect=['4', '15', '3', '6'])
    @patch('builtins.print')
    def test_ui_division(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("15.0 / 3.0 = 5.0")

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('builtins.print')
    def test_ui_division_by_zero(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Error: Cannot divide by zero")

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('builtins.print')
    def test_ui_clear(self, mock_print, mock_input):
        self.ui.calculator.add(5,5)
        self.ui.start()
        mock_print.assert_any_call("Calculator cleared!")
        self.assertEqual(self.ui.calculator.getResult(), 0.0)

    @patch('builtins.input', side_effect=['a', '6'])
    @patch('builtins.print')
    def test_ui_invalid_input(self, mock_print, mock_input):
        with self.assertRaises(ValueError):
            self.ui.getNumberInput("Enter a number: ")

    @patch('builtins.input', side_effect=['1', '5', '3', '2', '2', '6'])
    @patch('builtins.print')
    def test_ui_sequential_operations(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("5.0 + 3.0 = 8.0")
        mock_print.assert_any_call("8.0 - 2.0 = 6.0")

if __name__ == '__main__':
    import os
    import sys
    sys.path.insert(0, os.path.abspath('.'))
    from main import Calculator, CalculatorUI

    unittest.main(argv=['first-arg-is-ignored'], exit=False)