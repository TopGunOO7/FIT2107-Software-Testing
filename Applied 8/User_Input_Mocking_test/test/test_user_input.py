# from unittest import mock
from unittest.mock import patch
import unittest
# from Applied 8 import User_Input_Mocking
from src.user_input import *

class TestUserInput(unittest.TestCase):

    # @mock.patch('src.user_input.read_string')
    # def test_read_string(self):
    #     result = read_string("Enter a string: ")
    #     self.assertEqual(result, "Hello World")

    # @mock.patch('src.user_input.read_integer')
    # def test_read_integer(self):
    #     pass



    def test_is_int(self):
        # Testing valid and invalid integers
        self.assertTrue(is_int("123"))
        self.assertTrue(is_int("-456"))
        self.assertTrue(is_int("0"))
        self.assertFalse(is_int("12.34"))
        self.assertFalse(is_int("abc"))

    def test_is_float(self):
        # Testing valid and invalid floats
        self.assertTrue(is_float("12.34"))
        self.assertTrue(is_float("-56.78"))
        self.assertTrue(is_float("0.0"))
        self.assertTrue(is_float("123"))  # 123 is a valid float (it can be converted to 123.0)
        self.assertFalse(is_float("abc"))

    @patch('builtins.input', side_effect=['Hello World'])
    def test_read_string(self, mock_input):
        # Mocking input to simulate user typing 'Hello World'
        result = read_string("Enter a string: ")
        self.assertEqual(result, "Hello World")

    @patch('builtins.input', side_effect=['not a number', '10'])
    def test_read_integer(self, mock_input):
        # Mocking user input for invalid input first, then valid integer
        with patch('builtins.print') as mocked_print:
            result = read_integer("Enter an integer: ")
            mocked_print.assert_called_with("Please enter a whole number.")
        self.assertEqual(result, 10)

    @patch('builtins.input', side_effect=['not a float', '45.67'])
    def test_read_float(self, mock_input):
        # Mocking user input for invalid float, then valid float
        with patch('builtins.print') as mocked_print:
            result = read_float("Enter a float: ")
            mocked_print.assert_called_with("Please enter a decimal number.")
        self.assertEqual(result, 45.67)

    @patch('builtins.input', side_effect=['20', '2', '8'])
    def test_read_integer_range(self, mock_input):
        # Mocking user input with out-of-range value, then valid in-range integer
        with patch('builtins.print') as mocked_print:
            result = read_integer_range("Enter an integer between 3 and 10: ", 3, 10)
            mocked_print.assert_called_with("Please enter a value between 3 and 10")
        self.assertEqual(result, 8)

    @patch('builtins.input', side_effect=['15.5', '1.5', '7.5'])
    def test_read_float_range(self, mock_input):
        # Mocking user input with out-of-range float, then valid in-range float
        with patch('builtins.print') as mocked_print:
            result = read_float_range("Enter a float between 3.0 and 10.0: ", 3.0, 10.0)
            mocked_print.assert_called_with("Please enter a value between 3.0 and 10.0")
        self.assertEqual(result, 7.5)


