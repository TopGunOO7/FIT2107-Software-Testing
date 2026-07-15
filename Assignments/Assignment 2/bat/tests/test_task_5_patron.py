import unittest
from src.patron import Patron
from src.loan import Loan
from src.borrowable_item import BorrowableItem
from datetime import date


class TestPatron(unittest.TestCase):
    '''
    Unit tests for the Patron class.
    These tests cover finding loans, string representation of a patron, and 
    handling various patron attributes.
    '''

    def setUp(self):
        '''
        Setup method to initialize a Patron object with mock data before each test.
        This creates a Patron with valid ID, name, age, training records, and loans.
        '''
        # Create a mock Patron object with default attributes
        self.mock_patron = Patron()
        self.mock_patron._id = 101  # Set unique ID for the patron
        self.mock_patron._name = "John Cena"  # Set the patron's name
        self.mock_patron._age = 40  # Set the patron's age
        self.mock_patron._outstanding_fees = 0  # Set outstanding fees to 0 (no fees)
        self.mock_patron._carpentry_tool_training = True  # Carpentry training completed
        self.mock_patron._gardening_tool_training = True  # Gardening training completed
        self.mock_patron._makerspace_training = True  # Makerspace training completed
        self.mock_patron._loans = []  # Initialize the loans list as empty

        # Create a mock BorrowableItem object that represents a book
        self.mock_item = BorrowableItem()
        self.mock_item._id = 101  # Set unique ID for the item
        self.mock_item._name = "Test book"  # Set the item's name
        self.mock_item._type = "Book"  # Set the type of the item

        # Create a Loan object with the mock item and a due date
        self.loan = Loan(self.mock_item, date(2024, 10, 18))

        # Append the loan to the patron's list of loans
        self.mock_patron._loans.append(self.loan)

    def test_find_loan_that_exist(self):
        '''
        Test case for finding a loan that exists.
        This checks that the patron has a loan for the specified item ID.
        '''
        # Search for a loan for the item with ID 101
        loan_found = self.mock_patron.find_loan(self.mock_item._id)

        # Assert that a loan is found (loan_found should not be None)
        self.assertTrue(loan_found is not None)
        
        # Assert that the found loan's item ID matches the mock item's ID
        self.assertEqual(loan_found._item._id, self.mock_item._id)

    def test_find_loan_that_does_not_exist(self):
        '''
        Test case for finding a loan that does not exist.
        This checks that searching for a loan with an invalid item ID returns None.
        '''
        # Search for a loan using a non-existent item ID (999)
        loan_found = self.mock_patron.find_loan(999)

        # Assert that no loan is found (loan_found should be None)
        self.assertTrue(loan_found is None)

    def test_str(self):
        '''
        Test case for the string representation of a patron.
        This ensures that the __str__ method provides the correct formatted output for a patron.
        '''
        # Define the expected string output for the mock patron's details
        expected_string = (
            "Patron 101: John Cena (aged 40)\n"
            "Outstanding fees: $0\n"
            "Completed training:\n"
            " - gardening tools\n"
            " - carpentry tools\n"
            " - makerspace\n"
            "1 active loan:\n"
            " - Item 101: Test book (Book); due 18/10/2024")
        
        # Assert that the string representation of the patron matches the expected output
        self.assertEqual(str(self.mock_patron), expected_string)
