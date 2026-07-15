import unittest
from unittest import mock
from src.business_logic import (type_of_patron, can_borrow, can_borrow_book, can_borrow_gardening_tool, can_borrow_carpentry_tool, calculate_discount, process_loan)
from src.patron import Patron
from src.data_mgmt import DataManager
from src.loan import Loan 
from datetime import date
from src.borrowable_item import BorrowableItem
  
class TestBusinessLogic(unittest.TestCase):
    """
    Unit tests for the business logic of the borrowing system, including patron classification,
    borrowing eligibility, discount calculations, and loan processing.
    """

    def setUp(self):
        """
        Set up the test environment before each test method.
        This method initializes necessary objects and mock data used in the tests.
        """
        self.data_manager = DataManager() # Create a DataManager instance
        self.mock_item = BorrowableItem() # Create a mock BorrowableItem instance
        self.mock_patron = Patron() # Create a mock Patron instance
        self.mock_item._id = 101 # Set mock item ID
        self.mock_item._name = "Test Book" # Set mock item name
        self.mock_item._type = "Book" # Set mock item type
        self.mock_item._year = 2024 # Set mock item publication year
        self.mock_item._on_loan = 0 # Set number of items currently on loan
        self.mock_item._number_owned = 0  # Set number of items owned
        self.data_manager._catalogue_data = [self.mock_item] # Adding the mock item to the data manager's catalogue
        self.loan = Loan(self.mock_item, date(2024, 10, 18))  # Create a loan instance for the mock item


    def test_invalid_age(self):
        """Test that an invalid age returns "ERROR"."""
        self.assertEqual(type_of_patron(-1), "ERROR")
    
    def test_minor_age(self):
        """Test that ages between 0 and 17 return "Minor"."""
        self.assertEqual(type_of_patron(0), "Minor")
        self.assertEqual(type_of_patron(17), "Minor")

    def test_adult_age(self):
        """Test that ages between 18 and 89 return "Adult"."""
        self.assertEqual(type_of_patron(18), "Adult") 
        self.assertEqual(type_of_patron(89), "Adult")       

    def test_elderly_age(self):
        """Test that ages 90 and above return "Elderly"."""
        self.assertEqual(type_of_patron(90), "Elderly")

    def test_can_borrow_book(self):
        """Test borrowing a book under valid conditions."""
        self.assertEqual(can_borrow("Book", 25, 14, 0, True, True), True)

    def test_can_borrow_gardening_tool(self):
        """Test borrowing a gardening tool under valid conditions."""
        self.assertEqual(can_borrow("Gardening tool", 25, 14, 0, True, True), True)

    def test_can_borrow_carpentry_tool(self):
        """Test borrowing a carpentry tool under valid conditions."""
        self.assertEqual(can_borrow("Carpentry tool", 25, 14, 0, True, True), True)

    def test_can_borrow_invalid_item(self):
        """Test that an invalid item type returns False for borrowing."""
        self.assertEqual(can_borrow("Car", 25, 14, 0, True, True), False)

    def test_can_borrow_book_with_valid_length_of_loan(self):
        """Test that valid loan lengths for books return True."""
        self.assertEqual(can_borrow_book(25, 1, 0), True)
        self.assertEqual(can_borrow_book(25, 55, 0), True)

    def test_can_borrow_book_with_invalid_length_of_loan(self):
        """Test that invalid loan lengths for books return False."""
        self.assertEqual(can_borrow_book(25, 56, 0), False)
        self.assertEqual(can_borrow_book(25, 57, 0), False)
        
    def test_can_borrow_book_with_no_outstanding_fees(self):
        """Test that a book can be borrowed with no outstanding fees."""
        self.assertEqual(can_borrow_book(25, 14, 0), True)

    def test_can_borrow_book_with_outstanding_fees(self):
        """Test that a book cannot be borrowed with outstanding fees."""
        self.assertEqual(can_borrow_book(25, 14, 12), False)

    def test_can_borrow_gardening_tool_with_valid_training(self):
        """Test borrowing a gardening tool with valid training."""
        self.assertEqual(can_borrow_gardening_tool(19, 7, 0, True), True)

    def test_can_borrow_gardening_tool_with_invalid_training(self):
        """Test borrowing a gardening tool without valid training returns False."""
        self.assertEqual(can_borrow_gardening_tool(19, 7, 0, False), False)    

    def test_can_borrow_gardening_tool_with_outstanding_fees(self):
        """Test that a gardening tool cannot be borrowed with outstanding fees."""
        self.assertEqual(can_borrow_gardening_tool(19, 7, 10, True), False)

    def test_can_borrow_gardening_tool_with_no_outstanding_fees(self):
        """Test that a gardening tool can be borrowed with no outstanding fees."""
        self.assertEqual(can_borrow_gardening_tool(19, 7, 0, True), True)

    def test_can_borrow_gardening_tool_with_valid_length_of_loan(self):
        """Test that valid loan lengths for gardening tools return True."""
        self.assertEqual(can_borrow_gardening_tool(19, 28, 0, True), True)

    def test_can_borrow_gardening_tool_with_invalid_length_of_loan(self):
        """Test that invalid loan lengths for gardening tools return False."""
        self.assertEqual(can_borrow_gardening_tool(19, 29, 0, True), False)

    def test_can_borrow_carpentry_tool_with_valid_age(self):
        """Test borrowing a carpentry tool with valid ages returns True."""
        self.assertEqual(can_borrow_carpentry_tool(19, 9, 0, True), True)
        self.assertEqual(can_borrow_carpentry_tool(89, 9, 0, True), True)

    def test_can_borrow_carpentry_tool_with_invalid_age(self):
        """Test borrowing a carpentry tool with invalid ages returns False."""
        self.assertEqual(can_borrow_carpentry_tool(18, 9, 0, True), False)
        self.assertEqual(can_borrow_carpentry_tool(90, 9, 0, True), False)

    def test_can_borrow_carpentry_tool_with_valid_training(self):
        """Test borrowing a carpentry tool with valid training returns True."""
        self.assertEqual(can_borrow_carpentry_tool(19, 7, 0, True), True)

    def test_can_borrow_carpentry_tool_with_invalid_training(self):
        """Test borrowing a carpentry tool without valid training returns False."""
        self.assertEqual(can_borrow_carpentry_tool(19, 7, 0, False), False)    

    def test_can_borrow_carpentry_tool_with_outstanding_fees(self):
        """Test that a carpentry tool cannot be borrowed with outstanding fees."""
        self.assertEqual(can_borrow_carpentry_tool(19, 7, 10, True), False)

    def test_can_borrow_carpentry_tool_with_no_outstanding_fees(self):
        """Test that a carpentry tool can be borrowed with no outstanding fees."""
        self.assertEqual(can_borrow_carpentry_tool(19, 7, 0, True), True)

    def test_can_borrow_carpentry_tool_with_valid_length_of_loan(self):
        """Test that valid loan lengths for carpentry tools return True."""
        self.assertEqual(can_borrow_carpentry_tool(19, 14, 0, True), True)

    def test_can_borrow_carpentry_tool_with_invalid_length_of_loan(self):
        """Test that invalid loan lengths for carpentry tools return False."""
        self.assertEqual(can_borrow_carpentry_tool(19, 15, 0, True), False)

    def test_discount_error(self):
        """Test that a negative age returns "ERROR" for discount calculation."""
        self.assertEqual(calculate_discount(-1), "ERROR")

    def test_discount_0_percent(self):
        """Test that ages under 50 receive a 0% discount."""
        self.assertEqual(calculate_discount(0), 0)
        self.assertEqual(calculate_discount(49), 0)

    def test_discount_10_percent(self):
        """Test that ages between 50 and 64 receive a 10% discount."""
        self.assertEqual(calculate_discount(50), 10)
        self.assertEqual(calculate_discount(64), 10)

    def test_discount_15_percent(self):
        """Test that ages between 65 and 89 receive a 15% discount."""
        self.assertEqual(calculate_discount(65), 15)
        self.assertEqual(calculate_discount(89), 15)

    def test_discount_100_percent(self):
        """Test that ages 90 and above receive a 100% discount."""
        self.assertEqual(calculate_discount(90), 100)
        self.assertEqual(calculate_discount(99), 100)

    @mock.patch('src.business_logic.can_borrow')
    def test_loan_process_successful(self, mock_can_borrow):
        """Test the loan process is successful when borrowing conditions are met."""
        mock_can_borrow.return_value = True  # Mock can_borrow to return True
        process_loan(self.mock_patron, self.mock_item, 7)  # Process loan
        self.assertEqual(self.mock_item._on_loan, 1)  # Check item loan count
        self.assertEqual(len(self.mock_patron._loans), 1)  # Check patron loans

    @mock.patch('src.business_logic.can_borrow')
    def test_loan_process_unsuccessful(self, mock_can_borrow):
        """Test the loan process is unsuccessful when borrowing conditions are not met."""
        mock_can_borrow.return_value = False  # Mock can_borrow to return False
        process_loan(self.mock_patron, self.mock_item, 7)  # Process loan
        self.assertEqual(self.mock_item._on_loan, 0)  # Check item loan count
        self.assertEqual(len(self.mock_patron._loans), 0)  # Check patron loans
 
