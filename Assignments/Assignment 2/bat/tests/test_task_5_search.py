import unittest
from src.data_mgmt import DataManager
from src.search import ( find_patron_by_name, find_patron_by_age, find_patron_by_name_and_age, find_item_by_id)
from src.borrowable_item import BorrowableItem
  
class TestSearch(unittest.TestCase):
    """
    Unit tests for the Search functions that retrieve patrons and items 
    in the system.
    """

    def setUp(self):
        """
        Initialize the test environment before each test method is executed.
        This method sets up a DataManager instance, registers a test patron,
        and creates a mock BorrowableItem. The mock item is added to the 
        catalogue data to facilitate item search tests.
        """
        self.data_manager = DataManager() # Create a DataManager instance
        self.patron_name = "John Cena" # Test patron name
        self.patron_age = 100 # Test patron name
        self.data_manager.register_patron(self.patron_name, self.patron_age) # Register a patron with a predefined name and age in the data manager
        self.mock_item = BorrowableItem() # Create a mock BorrowableItem instance
        self.mock_item._id = 101  # Set mock item ID
        self.mock_item._name = "Test Book" # Set mock item name
        self.mock_item._type = "Book" # Set mock item type
        self.mock_item._year = 2024 # Set mock item publication year
        self.mock_item._number_owned = 0 # Set number of items owned
        self.mock_item._on_loan = 0 # Set number of items currently on loan
        self.data_manager._catalogue_data = [self.mock_item] # Adding the mock item to the data manager's catalogue

    def test_find_patron_by_name_successful(self):
        """
        Test the find_patron_by_name function when the patron exists.
        It should return a list containing the matching patron.
        """
        # Search for the patron by name
        patron_found = find_patron_by_name(self.patron_name, self.data_manager._patron_data)

        # Ensure exactly one patron is found
        self.assertEqual(len(patron_found), 1)  
        # Check that the name of the found patron matches the expected name
        self.assertEqual(patron_found[0]._name, self.patron_name)

    def test_find_patron_by_name_unsuccessful(self):
        """
        Test the find_patron_by_name function when the patron does not exist.
        It should return an empty list.
        """
        # Search for a non-existent patron by name
        patron_found = find_patron_by_name("Unknown", self.data_manager._patron_data)

        # Ensure no patrons are found
        self.assertEqual(len(patron_found), 0)  

    def test_find_patron_by_age_successful(self):
        """
        Test the find_patron_by_age function when the patron exists.
        It should return a list containing the matching patron.
        """
        # Search for the patron by age
        patron_found = find_patron_by_age(self.patron_age, self.data_manager._patron_data)

        # Ensure exactly one patron is found
        self.assertEqual(len(patron_found), 1)  
        # Check that the age of the found patron matches the expected age
        self.assertEqual(patron_found[0]._age, self.patron_age)  

    def test_find_patron_by_age_unsuccessful(self):
        """
        Test the find_patron_by_age function when the patron does not exist.
        It should return an empty list.
        """
        # Search for a non-existent patron by age
        patron_found = find_patron_by_age(500, self.data_manager._patron_data)

        # Ensure no patrons are found
        self.assertEqual(len(patron_found), 0)  

    def test_find_patron_by_name_and_age_successful(self):
        """
        Test the find_patron_by_name_and_age function when the patron exists.
        It should return the matching patron.
        """
        # Search for the patron by name and age
        patron_found = find_patron_by_name_and_age(self.patron_name, self.patron_age, self.data_manager._patron_data)

        # Check that the found patron's name matches the expected name
        self.assertEqual(patron_found._name, self.patron_name)  
        # Check that the found patron's age matches the expected age
        self.assertEqual(patron_found._age, self.patron_age)    

    def test_find_patron_by_name_and_age_unsuccessful(self):
        """
        Test the find_patron_by_name_and_age function when the patron does not exist.
        It should return None.
        """
        # Search for a non-existent patron by name and age
        patron_found = find_patron_by_name_and_age("Unknown", 500, self.data_manager._patron_data)

        # Ensure no patron is found
        self.assertEqual(patron_found, None)  

    def test_find_item_by_id_successful(self):
        """
        Test the find_item_by_id function when the item exists.
        It should return the matching item.
        """
        # Search for the item by its ID
        item_found = find_item_by_id(self.mock_item._id, self.data_manager._catalogue_data)

        # Check that the ID of the found item matches the expected ID
        self.assertEqual(item_found._id, self.mock_item._id)  

    def test_find_item_by_id_unsuccessful(self):
        """
        Test the find_item_by_id function when the item does not exist.
        It should return None.
        """
        # Search for a non-existent item by ID
        item_found = find_item_by_id(1000, self.data_manager._catalogue_data)

        # Ensure no item is found
        self.assertEqual(item_found, None)  
