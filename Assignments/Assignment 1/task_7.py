'''
Unit tests for task 7 of assignment 1.

Reminder, the method you are testing is:
    can_borrow(item_type, patron_age, length_of_loan, outstanding_fees, gardening_training, carpentry_training)
Data types and descriptions are provided in the assignment specification.

You can assume that the can_borrow method is already imported into this python module,
so you can call "can_borrow" directly.

Author: Gurgobind Singh
Student ID: 33524769
'''

import unittest

class TestCanBorrow(unittest):

    """
        Unit tests for the can_borrow function using the unittest framework.
        Each test checks if a patron can borrow an item under specified conditions.
    """

    def test_case_1(self):
        """Test an elderly patron borrowing a book with outstanding fees (should be allowed)."""
        self.assertEqual(can_borrow('Book', 93, 7, 1.00, True, True), True)

    def test_case_2(self):
        """Test an adult borrowing a book with no outstanding fees (should be allowed)."""
        self.assertEqual(can_borrow('Book', 18, 7, 0.00, False, False), True)

    def test_case_3(self):
        """Test an elderly patron borrowing a book for a long period with no outstanding fees (should be allowed)."""
        self.assertEqual(can_borrow('Book', 93, 14, 0.00, True, False), True)

    def test_case_4(self):
        """Test an elderly patron borrowing a book for a short period with no outstanding fees (should be allowed)."""
        self.assertEqual(can_borrow('Book', 93, 2, 0.00, True, True), True)

    def test_case_5(self):
        """Test a minor borrowing a book with no outstanding fees (should be allowed)."""
        self.assertEqual(can_borrow('Book', 16, 7, 0.00, True, True), True)

    def test_case_6(self):
        """Test a minor borrowing carpentry tools without training (should not be allowed)."""
        self.assertEqual(can_borrow('Carpentry', 16, 14, 0.00, False, True), False)

    def test_case_7(self):
        """Test an elderly patron borrowing carpentry tools with outstanding fees (should not be allowed)."""
        self.assertEqual(can_borrow('Carpentry', 93, 7, 1.00, True, False), False)

    def test_case_8(self):
        """Test an adult borrowing carpentry tools with outstanding fees (should not be allowed)."""
        self.assertEqual(can_borrow('Carpentry', 18, 14, 1.00, True, False), False)

    def test_case_9(self):
        """Test a minor borrowing carpentry tools with outstanding fees (should not be allowed)."""
        self.assertEqual(can_borrow('Carpentry', 16, 2, 1.00, False, False), False)

    def test_case_10(self):
        """Test a minor borrowing gardening tools with outstanding fees (should not be allowed)."""
        self.assertEqual(can_borrow('Gardening', 16, 2, 1.00, True, False), False)

    def test_case_11(self):
        """Test an adult borrowing gardening tools with outstanding fees (should not be allowed)."""
        self.assertEqual(can_borrow('Gardening', 18, 2, 1.00, False, True), False)

    def test_case_12(self):
        """Test an elderly patron borrowing gardening tools without training (should not be allowed)."""
        self.assertEqual(can_borrow('Gardening', 93, 14, 0.00, False, True), False)

    def test_case_13(self):
        """Test a minor borrowing gardening tools with training (should be allowed)."""
        self.assertEqual(can_borrow('Gardening', 16, 7, 0.00, True, True), True)

