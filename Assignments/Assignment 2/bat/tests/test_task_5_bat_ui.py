import unittest
from unittest import mock
from src.bat_ui import BatUI
from src.data_mgmt import DataManager
from src.borrowable_item import BorrowableItem
from src.patron import Patron
from src.loan import Loan
from datetime import date

class TestBatUI(unittest.TestCase):
    """
    Unit tests for the BatUI class, which handles the user interface interactions 
    for loaning and returning items in the system.
    """

    def setUp(self):
        """
        Initializes the necessary objects and data for the tests. 
        This includes setting up a DataManager, BatUI instance, 
        BorrowableItem, and Patron for testing purposes.
        """

        self.data_manager = DataManager() # Create an instance of DataManager
        self.ui = BatUI(self.data_manager) # Create an instance of BatUI with the data manager

        # Mocking an item and a patron
        self.mock_item = BorrowableItem() # Create a mock item instance
        self.mock_patron = Patron()  # Create a mock patron instance
        self.mock_item._id = 101 # Set mock item ID
        self.mock_item._name = "Test Book"  # Set mock item name
        self.mock_item._type = "Book"  # Set mock item type
        self.mock_item._year = 2024  # Set mock item publication year
        self.mock_item._number_owned = 0 # Set number of items owned
        self.mock_item._on_loan = 0 # Set number of items currently on loan
 
        # Adding the mock item to the data manager's catalogue
        self.data_manager._catalogue_data = [self.mock_item]

        # Setting up a mock patron and loan details
        self.mock_patron.set_new_patron_data(101, "John Cena", 40) # Set mock patron's data
        self.loan = Loan(self.mock_item, date(2024, 10, 18))  # Create a loan instance for the mock item
        self.mock_patron._loans.append(self.loan)  # Add loan to the mock patron's loan list

    @mock.patch("src.business_logic.process_loan")
    @mock.patch("src.user_input.read_integer_range")
    @mock.patch("src.search.find_patron_by_name_and_age")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.user_input.read_string")
    @mock.patch("src.user_input.read_bool")
    @mock.patch("src.search.find_item_by_id")
    @mock.patch("src.user_input.read_integer")
    def test_successful_loan_item(self, read_integer, find_item_by_id, read_bool, read_string, read_age, find_patron_by_name_and_age, integer_range, loan_process):
        """
        Tests the successful loan of an item to a patron.
        The test ensures that after the loan process, the UI navigates 
        back to the MAIN MENU.
        """

         # Setting up mock return values
        read_integer.return_value = self.mock_item._id # Mock the item ID input
        find_item_by_id.return_value = self.mock_item # Mock finding the item by ID
        read_bool.return_value = "y"   # Mock confirming the loan with a 'yes'
        read_string.return_value = self.mock_patron._name  # Mock patron name input
        read_age.return_value = self.mock_patron._age  # Mock patron age input
        find_patron_by_name_and_age.return_value = self.mock_patron # Mock finding the patron
        integer_range.return_value = self.mock_item._id  # Mock the range selection for item ID
        loan_process.return_value = True  # Mock successful loan processing
 
        # Execute loan process
        self.ui._current_screen = self.ui._loan_item() # Call the loan item method
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU") # Check if UI navigated to MAIN MENU

    @mock.patch("src.business_logic.process_loan")
    @mock.patch("src.user_input.read_integer_range")
    @mock.patch("src.search.find_patron_by_name_and_age")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.user_input.read_string")
    @mock.patch("src.user_input.read_bool")
    @mock.patch("src.search.find_item_by_id")
    @mock.patch("src.user_input.read_integer")
    def test_unsuccessful_loan_item(self, read_integer, find_item_by_id, read_bool, read_string, read_age, find_patron_by_name_and_age, integer_range, loan_process):
        """
        Tests the scenario where the loan process is unsuccessful.
        The UI should navigate back to the MAIN MENU in this case.
        """

        # Setting up mock return values
        read_integer.return_value = self.mock_item._id  # Mock the item ID input
        find_item_by_id.return_value = self.mock_item # Mock finding the item by ID
        read_bool.return_value = "y"  # Mock confirming the loan with a 'yes'
        read_string.return_value = self.mock_patron._name  # Mock patron name input
        read_age.return_value = self.mock_patron._age # Mock patron age input
        find_patron_by_name_and_age.return_value = self.mock_patron  # Mock finding the patron
        integer_range.return_value = self.mock_item._id # Mock the range selection for item ID
        loan_process.return_value = False # Mock unsuccessful loan processing
 
        # Execute loan process
        self.ui._current_screen = self.ui._loan_item() # Call the loan item method
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU") # Check if UI navigated to MAIN MENU

    @mock.patch("src.business_logic.process_loan")
    @mock.patch("src.user_input.read_integer_range")
    @mock.patch("src.search.find_patron_by_name_and_age")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.user_input.read_string")
    @mock.patch("src.user_input.read_bool")
    @mock.patch("src.search.find_item_by_id")
    @mock.patch("src.user_input.read_integer")
    def test_loan_item_for_patron_not_found(self, read_integer, find_item_by_id, read_bool, read_string, read_age, find_patron_by_name_and_age, integer_range, loan_process):
        """
        Tests the loan process when the patron is not found.
        The UI should navigate back to the MAIN MENU in this case.
        """

        # Setting up mock return values
        read_integer.return_value = self.mock_item._id # Mock the item ID input
        find_item_by_id.return_value = self.mock_item # Mock finding the item by ID
        read_bool.return_value = "y"  # Mock confirming the loan with a 'yes'
        read_string.return_value = "Unknown" # Simulate input for a patron that does not exist
        read_age.return_value = 99 # Mock patron age input
        find_patron_by_name_and_age.return_value = None # Mock patron not found
        integer_range.return_value = self.mock_item._id # Mock the range selection for item ID
        loan_process.return_value = False # Mock unsuccessful loan processing

        # Execute loan process
        self.ui._current_screen = self.ui._loan_item()  # Call the loan item method
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU") # Check if UI navigated to MAIN MENU

    @mock.patch("src.search.find_item_by_id")
    @mock.patch("src.user_input.read_integer")
    def test_loan_item_for_item_not_found(self, mock_input, mock_search):
        """
        Tests the loan process when an item is not found.
        The UI should navigate back to the MAIN MENU in this case.
        """

        mock_input.return_value = -1  # Simulating invalid item ID
        mock_search.return_value = None # Simulating item not found

        # Execute loan process
        self.ui._current_screen = self.ui._loan_item() # Call the loan item method
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")  # Check if UI navigated to MAIN MENU

    @mock.patch("src.user_input.read_bool")
    @mock.patch("src.search.find_item_by_id")
    @mock.patch("src.user_input.read_integer")
    def test_cancel_loan_item(self, read_integer, find_item_by_id, read_bool):
        """
        Tests the cancellation of the loan process.
        The UI should navigate back to the MAIN MENU after cancellation.
        """

        read_integer.return_value = self.mock_item._id # Mock the item ID input
        find_item_by_id.return_value = self.mock_item # Mock finding the item by ID
        read_bool.return_value = "n"  # Simulating cancellation with a 'no'

        # Execute loan process
        self.ui._loan_item() # Call the loan item method
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU") # Check if UI navigated to MAIN MENU

    @mock.patch("src.business_logic.process_return")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.search.find_patron_by_name_and_age")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.user_input.read_string")
    def test_successful_return_item(self, read_string, read_integer, find_patron_name_and_age, read_integer2, return_process):
        """
        Tests the successful return of an item by a patron.
        The UI should navigate back to the MAIN MENU after the return.
        """

        read_string.return_value = self.mock_patron._name # Mock patron name input
        read_integer.return_value = self.mock_patron._age # Mock patron age input
        find_patron_name_and_age.return_value = self.mock_patron  # Mock finding the patron
        read_integer2.return_value = self.mock_item._id  # Mock item ID input for return
        return_process.return_value = True  # Mock successful return processing

        # Execute return process
        self.ui._return_item()  # Call the return item method
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")  # Check if UI navigated to MAIN MENU

    @mock.patch("src.business_logic.process_return")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.search.find_patron_by_name_and_age")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.user_input.read_string")
    def test_return_item_successful_after_multiple_attempts(self, read_string, read_integer, find_patron_by_name_and_age, read_integer2, return_process):
        """
        Tests the return process of an item with multiple attempts.
        The UI should navigate back to the MAIN MENU after a successful return.
        """

        read_string.return_value = self.mock_patron._name # Mock patron name input
        read_integer.return_value = self.mock_patron._age # Mock patron age input
        find_patron_by_name_and_age.return_value = self.mock_patron # Mock finding the patron
        read_integer2.side_effect = [7, 11, 0, 99, self.mock_item._id] # Simulate multiple item ID inputs, with the last being valid
        return_process.return_value = True # Mock successful return processing

        # Execute return process
        self.ui._current_screen = self.ui._return_item() # Call the return item method
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")  # Check if UI navigated to MAIN MENU

    @mock.patch("src.search.find_patron_by_name_and_age")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.user_input.read_string")
    def test_return_item_unsuccessful_for_patron_not_found(self, read_string, read_int, find_patron_by_name_and_age):
        """
        Tests the return process when the patron is not found.
        The UI should navigate back to the MAIN MENU in this case.
        """

        read_string.return_value = "Unknown" # Simulating unknown patron
        read_int.return_value = 1000
        find_patron_by_name_and_age.return_value = None # Simulating patron not found

        # Execute return process
        self.ui_current_screen = self.ui._return_item() # Call the return item method
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")  # Check if UI navigated to MAIN MENU

    @mock.patch("src.search.find_patron_by_name")
    @mock.patch("src.user_input.read_string")
    @mock.patch("src.user_input.read_integer_range")
    def test_successful_search_for_patron_by_name(self, read_integer_range, read_string, find_patron_by_name):
        """
        Tests the search functionality for a patron by their name.
        This test simulates a successful search where the patron 
        is found based on the provided name. It ensures that the 
        UI remains on the "SEARCH FOR PATRON" screen after the 
        operation is complete.
        """

        read_integer_range.return_value = 1 # Simulating the selection of a search option
        read_string.return_value = self.mock_patron._name # Simulating the input of the patron's name
        find_patron_by_name.return_value = [self.mock_patron] # Mocking the search result to return the mock patron

        # Execute the search process
        self.ui._current_screen = self.ui._search_for_patron() # Call the search for patron method
        self.assertEqual(self.ui.get_current_screen(), "SEARCH FOR PATRON") # Check if UI remains in SEARCH FOR PATRON

    @mock.patch("src.search.find_patron_by_age")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.user_input.read_integer_range")
    def test_successful_search_for_patron_by_age(self, read_integer_range, read_integer, find_patron_by_age):
        """
        Tests the search functionality for a patron by their age.
        This test simulates a successful search where the patron 
        is found based on the provided age. It ensures that the 
        UI remains on the "SEARCH FOR PATRON" screen after the 
        operation is complete.
        """

        read_integer_range.return_value = 2  # Simulating the selection of a search option
        read_integer.return_value = self.mock_patron._age # Simulating the input of the patron's age
        find_patron_by_age.return_value = [self.mock_patron]  # Mocking the search result to return the mock patron

         # Execute the search process
        self.ui._current_screen = self.ui._search_for_patron() # Call the search for patron method
        self.assertEqual(self.ui.get_current_screen(), "SEARCH FOR PATRON") # Check if UI remains in SEARCH FOR PATRON

    @mock.patch("src.search.find_patron_by_name")
    @mock.patch("src.user_input.read_string")
    @mock.patch("src.user_input.read_integer_range")
    def test_unsuccessful_search_for_patron_by_name(self, read_integer_range, read_string, find_patron_by_name):
        """
        Tests the search functionality for a patron by name when 
        the patron is not found. This test simulates a search 
        where no matching patron exists. It ensures that the 
        UI remains on the "SEARCH FOR PATRON" screen after the 
        operation is complete.
        """

        read_integer_range.return_value = 1 # Simulating the selection of a search option
        read_string.return_value = "Unknown"  # Simulating the input of an unknown patron's name
        find_patron_by_name.return_value = [] # Mocking the search result to indicate no patrons found

        # Execute the search process
        self.ui._current_screen = self.ui._search_for_patron() # Call the search for patron method
        self.assertEqual(self.ui.get_current_screen(), "SEARCH FOR PATRON") # Check if UI remains in SEARCH FOR PATRON

    @mock.patch("src.search.find_patron_by_age")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.user_input.read_integer_range")
    def test_unsuccessful_search_for_patron_by_age(self, read_integer_range, read_integer, find_patron_by_age):
        """
        Tests the search functionality for a patron by age when 
        the patron is not found. This test simulates a search 
        where no matching patron exists. It ensures that the 
        UI remains on the "SEARCH FOR PATRON" screen after the 
        operation is complete.
        """

        read_integer_range.return_value = 2 # Simulating the selection of a search option
        read_integer.return_value = 1000 # Simulating the input of an invalid age
        find_patron_by_age.return_value = [] # Mocking the search result to indicate no patrons found

        # Execute the search process
        self.ui._current_screen = self.ui._search_for_patron() # Call the search for patron method
        self.assertEqual(self.ui.get_current_screen(), "SEARCH FOR PATRON") # Check if UI remains in SEARCH FOR PATRON

    @mock.patch("src.user_input.read_integer")
    def test_search_for_patron_cancel(self, read_integer):
        """
        Tests the cancellation of the patron search process.
        This test simulates a user choosing to cancel the search, 
        ensuring that the UI navigates back to the "MAIN MENU."
        """

        read_integer.return_value = 3  # Simulating a cancellation input
        
        # Execute the search process
        self.ui._current_screen = self.ui._search_for_patron() # Call the search for patron method
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")  # Check if UI navigated to MAIN MENU

    @mock.patch("src.search.find_patron_by_name")
    @mock.patch("src.user_input.read_string")
    @mock.patch("src.user_input.read_integer")
    def test_search_for_patron_successful_after_multiple_attempts(self, read_int, read_string, find_patron_by_name):
        """
        Tests the search functionality for a patron by name with 
        multiple attempts. This test simulates several failed attempts 
        followed by a successful search, ensuring that the UI 
        remains on the "SEARCH FOR PATRON" screen after the operation 
        is complete.
        """

        read_int.side_effect = [0, 10, 1000, -1, 1] # Simulating multiple input attempts
        read_string.return_value = self.mock_patron._name  # Simulating the input of the patron's name
        find_patron_by_name.return_value = [self.mock_patron] # Mocking the search result to return the mock patron

        # Execute the search process
        self.ui._current_screen = self.ui._search_for_patron() # Call the search for patron method
        self.assertEqual(self.ui.get_current_screen(), "SEARCH FOR PATRON") # Check if UI remains in SEARCH FOR PATRON

    @mock.patch("src.user_input.read_integer_range")
    @mock.patch("src.user_input.read_string")
    def test_register_patron_successful(self, read_string, read_integer_range):
        """
        Tests the successful registration of a new patron.
        This test simulates input for the patron's name and age, 
        ensuring that the UI navigates back to the "MAIN MENU" 
        after the registration is complete.
        """

        read_string.return_value = self.mock_patron._name # Simulating the input of the patron's name
        read_integer_range.return_value = self.mock_patron._age # Simulating the input of the patron's age

        # Execute the registration process
        self.ui._current_screen = self.ui._register_patron() # Call the register patron method
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")  # Check if UI navigated to MAIN MENU

    @mock.patch("src.business_logic.can_use_makerspace")
    @mock.patch("src.search.find_patron_by_name_and_age")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.user_input.read_string")
    def test_successful_access_makerspace(self, read_string, read_integer, find_patron_name_and_age, can_use_makerspace):
        """
        Tests the successful access to the makerspace by a patron.
        This test simulates a successful check for a patron's eligibility, 
        ensuring that the UI navigates back to the "MAIN MENU" after access is granted.
        """

        read_string.return_value = self.mock_patron._name  # Simulating the input of the patron's name
        read_integer.return_value = self.mock_patron._age # Simulating the input of the patron's age
        find_patron_name_and_age.return_value = self.mock_patron  # Mocking the search result to return the mock patron
        can_use_makerspace.return_value = True  # Mocking the eligibility check to return True

        # Execute the access process
        self.ui._current_screen = self.ui._access_makerspace() # Call the access makerspace method
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")  # Check if UI navigated to MAIN MENU

    @mock.patch("src.business_logic.can_use_makerspace")
    @mock.patch("src.search.find_patron_by_name_and_age")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.user_input.read_string")
    def test_unsuccessful_access_makerspace(self, read_string, read_integer, find_patron_name_and_age, can_use_makerspace):
        """
        Tests the unsuccessful access to the makerspace by a patron.
        This test simulates a failed check for a patron's eligibility, 
        ensuring that the UI navigates back to the "MAIN MENU" after access is denied.
        """

        read_string.return_value = self.mock_patron._name  # Simulating the input of the patron's name
        read_integer.return_value = self.mock_patron._age # Simulating the input of the patron's age
        find_patron_name_and_age.return_value = self.mock_patron # Mocking the search result to return the mock patron
        can_use_makerspace.return_value = False # Mocking the eligibility check to return False

        # Execute the access process
        self.ui._current_screen = self.ui._access_makerspace() # Call the access makerspace method
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")  # Check if UI navigated to MAIN MENU

    @mock.patch("src.search.find_patron_by_name_and_age")
    @mock.patch("src.user_input.read_integer")
    @mock.patch("src.user_input.read_string")
    def test_unsuccessful_access_makerspace_for_patron_not_found(self, read_string, read_integer, find_patron_by_name_and_age):
        """
        Tests the scenario where a patron is not found when trying to 
        access the makerspace. This test simulates a search for a 
        non-existent patron, ensuring that the UI navigates back 
        to the "MAIN MENU" after the failed access attempt.
        """

        read_string.return_value = "Unknown" # Simulating the input of an unknown patron's name
        read_integer.return_value = 1000 # Simulating the input of an invalid age
        find_patron_by_name_and_age.return_value = None # Mocking the search result to indicate patron not found

        # Execute the access process
        self.ui._current_screen = self.ui._access_makerspace() # Call the access makerspace method
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")  # Check if UI navigated to MAIN MENU





