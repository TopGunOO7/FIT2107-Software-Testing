import unittest
from unittest import mock
from src.user_input import (is_int, is_float, read_string, read_integer, read_float, read_integer_range, read_float_range, read_bool)

class TestUserInput(unittest.TestCase):
    ''' 
    Test suite for the user input functions in the system.
    This class contains tests for verifying the functionality of functions
    that read and validate user input.
    '''

    def test_is_int_with_int(self):
        ''' Test if the function correctly identifies a valid integer input. '''
        self.assertTrue(is_int('10'))

    def test_is_int_with_str(self):
        ''' Test if the function correctly identifies an invalid integer input. '''
        self.assertFalse(is_int('FIT2107'))

    def test_is_float_with_float(self):
        ''' Test if the function correctly identifies a valid float input. '''
        self.assertTrue(is_float('9.5'))

    def test_is_float_with_str(self):
        ''' Test if the function correctly identifies an invalid float input. '''
        self.assertFalse(is_float('FIT2107'))

    @mock.patch('builtins.input')
    def test_read_str(self, inp):
        ''' Test if read_string correctly returns user input. '''
        inp.return_value = 'FIT2107'
        self.assertEqual('FIT2107', read_string(''))

    @mock.patch('src.user_input.read_string')
    def test_read_int_with_int(self, readstr):
        ''' Test if read_integer correctly returns a valid integer input. '''
        readstr.return_value = '10'
        self.assertEqual(10, read_integer(''))
    
    @mock.patch('src.user_input.read_string')
    def test_read_int_with_str_first(self, readstr):
        ''' Test if read_integer handles invalid input first and then a valid integer. '''
        readstr.side_effect = ['FIT2107', '10']
        self.assertEqual(10, read_integer(''))

    @mock.patch('src.user_input.read_string')
    def test_read_float_with_int(self, readstr):
        ''' Test if read_float correctly returns a valid float input. '''
        readstr.return_value = '9.5'
        self.assertEqual(9.5, read_float(''))
    
    @mock.patch('src.user_input.read_string')
    def test_read_float_with_str_first(self, readstr):
        ''' Test if read_float handles invalid input first and then a valid float. '''
        readstr.side_effect = ['FIT2107', '9.5']
        self.assertEqual(9.5, read_float(''))

    @mock.patch('src.user_input.read_string')
    def test_read_int_range_in_range(self, readstr):
        ''' Test if read_integer_range correctly returns an integer within a specified range. '''
        readstr.return_value = '3'
        self.assertEqual(3, read_integer_range('', 0, 6))

    @mock.patch('src.user_input.read_string')
    def test_read_int_range_out_of_range_first(self, readstr):
        ''' 
        Test if read_integer_range prompts for input until a valid integer 
        within the specified range is entered after invalid inputs.
        '''
        readstr.side_effect = ['-1', '7', '8', '9', '3']
        self.assertEqual(3, read_integer_range('', 0, 6))

    @mock.patch('src.user_input.read_string')
    def test_read_float_range_in_range(self, readstr):
        ''' Test if read_float_range correctly returns a float within a specified range. '''
        readstr.return_value = '3.5'
        self.assertEqual(3.5, read_float_range('', 0, 6))

    @mock.patch('src.user_input.read_string')
    def test_read_float_range_out_of_range_first(self, readstr):
        ''' 
        Test if read_float_range prompts for input until a valid float 
        within the specified range is entered after invalid inputs.
        '''
        readstr.side_effect = ['-1.5', '6.5', '9', '3.5']
        self.assertEqual(3.5, read_float_range('', 0, 6))

    @mock.patch('src.user_input.read_string')
    def test_read_bool_with_Y(self, readstr):
        ''' Test if read_bool correctly returns 'y' for uppercase 'Y'. '''
        readstr.return_value = 'Y'
        self.assertEqual('y', read_bool(''))

    @mock.patch('src.user_input.read_string')
    def test_read_bool_with_y(self, readstr):
        ''' Test if read_bool correctly returns 'y' for lowercase 'y'. '''
        readstr.return_value = 'y'
        self.assertEqual('y', read_bool(''))

    @mock.patch('src.user_input.read_string')
    def test_read_bool_with_N(self, readstr):
        ''' Test if read_bool correctly returns 'n' for uppercase 'N'. '''
        readstr.return_value = 'N'
        self.assertEqual('n', read_bool(''))

    @mock.patch('src.user_input.read_string')
    def test_read_bool_with_n(self, readstr):
        ''' Test if read_bool correctly returns 'n' for lowercase 'n'. '''
        readstr.return_value = 'n'
        self.assertEqual('n', read_bool(''))

    @mock.patch('src.user_input.read_string')
    def test_read_bool_with_multiple_invalid_then_valid_input(self, readstr):
        ''' 
        Test if read_bool prompts for input until a valid boolean 
        value is entered after multiple invalid inputs.
        '''
        readstr.side_effect = ['G', 'x', 'Z', 'y']
        self.assertEqual('y', read_bool(''))
