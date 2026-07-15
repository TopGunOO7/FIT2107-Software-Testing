'''
Unit tests for task 6 of assignment 1.

Reminder, the method you are testing is:
    type_of_patron(age)
Data types and descriptions are provided in the assignment specification.

You can assume that the type_of_patron method is already imported into this python module,
so you can call "type_of_patron" directly.

Author: Gurgobind Singh 
Student ID: 33524769
'''

import unittest

class TestTypeOfPatron (unittest.TestCase):

    """
    Test cases for a method called 'type_of_patron' by using only equivalence partitioning, boundary value analysis, or both.
    """

    # Boundary Value Analysis: Testing the lower boundary of an invalid age (0).
    def test_invalid_age_zero(self):
        self.assertEqual(type_of_patron(0), "ERROR")

    # Equivalence Partitioning: Testing a negative age, which is outside valid range.
    def test_invalid_age_negative(self):
        self.assertEqual(type_of_patron(-1), "ERROR")

    # Boundary Value Analysis: Testing the lower boundary of the "Minor" age group.
    def test_minor_lower_boundary(self):
        self.assertEqual(type_of_patron(1), "Minor")

    # Equivalence Partitioning: Testing a value inside the "Minor" age group.
    def test_minor(self):
        self.assertEqual(type_of_patron(9), "Minor")

    # Boundary Value Analysis: Testing the upper boundary of the "Minor" age group.
    def test_minor_upper_boundary(self):
        self.assertEqual(type_of_patron(17), "Minor")

    # Boundary Value Analysis: Testing the lower boundary of the "Adult" age group.
    def test_adult_lower_boundary(self):
        self.assertEqual(type_of_patron(18), "Adult")

    # Equivalence Partitioning: Testing a value inside the "Adult" age group.
    def test_adult(self):
        self.assertEqual(type_of_patron(55), "Adult")

    # Boundary Value Analysis: Testing the upper boundary of the "Adult" age group.
    def test_adult_upper_boundary(self):
        self.assertEqual(type_of_patron(89), "Adult")

    # Boundary Value Analysis: Testing the lower boundary of the "Elderly" age group.
    def test_elderly_lower_boundary(self):
        self.assertEqual(type_of_patron(90), "Elderly")

    # Equivalence Partitioning: Testing a value inside the "Elderly" age group.
    def test_elderly(self):
        self.assertEqual(type_of_patron(100), "Elderly")

    # Boundary Value Analysis: Testing the upper boundary of the "Elderly" age group (assuming 100 is valid).
    def test_elderly_upper_boundary(self):
        self.assertEqual(type_of_patron(100), "Elderly")

    # Boundary Value Analysis: Testing the transition from "Elderly" to an invalid age (assuming 101+ is invalid).
    def test_invalid_age_after_elderly(self):
        self.assertEqual(type_of_patron(101), "ERROR") 

