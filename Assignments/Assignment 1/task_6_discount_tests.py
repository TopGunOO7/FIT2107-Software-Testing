'''
Unit tests for task 6 of assignment 1.

Reminder, the method you are testing is:
    calculate_discount(age)
Data types and descriptions are provided in the assignment specification.

You can assume that the calculate_discount method is already imported into this python module,
so you can call "calculate_discount" directly.

Author: Gurgobind Singh 
Student ID: 33524769
'''
import unittest

class TestCalculateDiscount(unittest.TestCase):

    """
    Test cases for a method called 'calculate_discount' by using only equivalence partitioning, boundary value analysis, or both.
    """

    # Equivalence Partitioning: Testing a negative age, which is invalid.
    def test_invalid_negative_age(self):
        self.assertEqual(calculate_discount(-1), "ERROR")

    # Boundary Value Analysis: Testing an invalid boundary value at age 0, which is below the valid age range.
    def test_invalid_zero_age(self):
        self.assertEqual(calculate_discount(0), "ERROR")

    # Boundary Value Analysis: Testing the lower boundary for no discount (age 1).
    def test_no_discount_lower_boundary(self):
        self.assertEqual(calculate_discount(1), 0)

    # Equivalence Partitioning: Testing a value inside the no-discount range.
    def test_no_discounty(self):
        self.assertEqual(calculate_discount(30), 0)

   # Boundary Value Analysis: Testing the upper boundary for no discount (age 50).
    def test_no_discount_upper_boundary(self):
        self.assertEqual(calculate_discount(50), 0)

    # Boundary Value Analysis: Testing the lower boundary for 10% discount (age 51).
    def test_ten_percent_discount_lower_boundary(self):
        self.assertEqual(calculate_discount(51), 10)

    # Equivalence Partitioning: Testing a value inside the 10% discount range.
    def test_ten_percent_discount(self):
        self.assertEqual(calculate_discount(57), 10)
   
    # Boundary Value Analysis: Testing the upper boundary for 10% discount (age 64).
    def test_ten_percent_discount_upper_boundary(self):
        self.assertEqual(calculate_discount(64), 10)

    # Boundary Value Analysis: Testing the lower boundary for 15% discount (age 65).
    def test_fifteen_percent_discount_lower_boundary(self):
        self.assertEqual(calculate_discount(65), 15)

    # Equivalence Partitioning: Testing a value inside the 15% discount range.
    def test_fifteen_percent_discount(self):
        self.assertEqual(calculate_discount(77), 15)

    # Boundary Value Analysis: Testing the upper boundary for 15% discount (age 89).
    def test_fifteen_percent_discount_upper_boundary(self):
        self.assertEqual(calculate_discount(89), 15)

    # Boundary Value Analysis: Testing the lower boundary for full discount (age 90).
    def test_full_discount_lower_boundary(self):
        self.assertEqual(calculate_discount(90), 100)

    # Equivalence Partitioning: Testing a value inside the full discount range.
    def test_full_discount(self):
        self.assertEqual(calculate_discount(97), 100)

    # Boundary Value Analysis: Testing the upper boundary for full discount (age 100).
    def test_full_discount_upper_boundary(self):
        self.assertEqual(calculate_discount(100), 100)

    # Equivalence Partitioning: Testing a value outside the valid age range (above 100).
    def test_invalid_high_age(self):
        self.assertEqual(calculate_discount(101), "ERROR")


