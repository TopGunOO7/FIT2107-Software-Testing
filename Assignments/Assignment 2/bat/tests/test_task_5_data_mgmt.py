import unittest
from src.data_mgmt import DataManager
from src.borrowable_item import BorrowableItem
import src.config as config
import json


class TestDataMgmt(unittest.TestCase):
    """
    Unit tests for the DataManager class, which handles the loading, saving, and registration
    of patrons and items in the catalogue. These tests aim to ensure the correct functionality
    of data management operations.
    """

    def setUp(self):
        """
        Common setup for all tests. Initializes a DataManager instance and sample data for testing.
        """
        self.data_manager = DataManager()  # Instantiate the DataManager object
        self.patron_name = "John Cena"  # Sample patron name
        self.patron_age = 40  # Sample patron age
        self.item_name = "Test book"  # Sample item name for testing catalogue functionality
        self.item_id = 101  # Sample item ID
        self.item_type = "Book"  # Type of the item
        self.year = 2024  # Publication year for the item
        self.number_owned = 5  # Number of copies available
        self.on_loan = 0  # Number of copies currently on loan

    def test_register_patron(self):
        """
        Test registering a new patron. Verifies that a patron is correctly added to the 
        patron list with a unique ID, and that the patron's attributes (name, age) match.
        """
        self.data_manager.register_patron(self.patron_name, self.patron_age)
        
        # Ensure that a new patron was added
        self.assertEqual(len(self.data_manager._patron_data), 101) 
        
        # Check the details of the newly added patron
        new_patron = self.data_manager._patron_data[-1]  
        self.assertEqual(new_patron._id, 101)  # Ensure the patron ID is correct
        self.assertEqual(new_patron._name, self.patron_name)  # Check patron's name
        self.assertEqual(new_patron._age, self.patron_age)  # Check patron's age

    def test_load_patrons(self):
        """
        Test loading patron data from file. Ensures that the correct number of patrons are loaded.
        """
        # Verify the number of patrons loaded is as expected (100 patrons for this test setup)
        self.assertEqual(len(self.data_manager._patron_data), 100)

    def test_load_patrons_error(self):
        """
        Test loading patron data with an invalid file path. 
        Ensures that the system exits with an error message.
        """
        # Set an invalid path for testing
        config.PATRON_DATA = "invalid_path.json"
        error_occurred = False
        try:
            # Attempt to load patrons from an invalid file
            self.data_manager.load_patrons()
        except SystemExit:
            error_occurred = True  # Error occurred as expected

        self.assertTrue(error_occurred)  # Assert that the error handling was triggered
        config.PATRON_DATA = "data/patrons.json"  # Restore original path

    def test_load_catalogue(self):
        """
        Test loading catalogue data from file. Ensures that the correct number of items are loaded.
        """
        # Check if 7 items are loaded in the catalogue
        self.assertEqual(len(self.data_manager._catalogue_data), 7)

    def test_load_catalogue_error(self):
        """
        Test loading catalogue data with an invalid file path. 
        Ensures that the system exits with an error message.
        """
        # Set an invalid path for testing
        config.CATALOGUE_DATA = "invalid_catalogue_path.json"
        error_occurred = False
        try:
            # Attempt to load catalogue from an invalid file
            self.data_manager.load_catalogue()
        except SystemExit:
            error_occurred = True  # Error occurred as expected

        self.assertTrue(error_occurred)  # Assert that the error handling was triggered
        config.CATALOGUE_DATA = "data/catalogue.json"  # Restore original path

    def test_save_patrons(self):
        """
        Test saving patron data to a file. Verifies that after registering a new patron, 
        the data is correctly saved to the specified file.
        """
        # Override config for testing purposes
        config.PATRON_DATA = "test_save_patron_data.json"

        # Register a new patron and save the updated patron data
        self.data_manager.register_patron(self.patron_name, self.patron_age)
        self.data_manager.save_patrons()

        # Load the saved patron data from the file and verify its contents
        with open("test_save_patron_data.json", 'r') as saved_patron_file:
            saved_patrons_data = json.load(saved_patron_file)

        # Ensure that the new patron was saved correctly
        self.assertEqual(len(saved_patrons_data), 101)
        self.assertEqual(saved_patrons_data[100]["name"], self.patron_name)
        self.assertEqual(saved_patrons_data[100]["age"], self.patron_age)
        
        # Restore original config path
        config.PATRON_DATA = "data/patrons.json"

    def test_save_catalogue(self):
        """
        Test saving catalogue data to a file. Ensures that after adding a new item to the catalogue,
        the data is correctly saved to the specified file.
        """
        # Override config for testing purposes
        config.CATALOGUE_DATA = "test_save_catalogue_data.json"

        # Create a new item and add it to the catalogue
        borrowable_item = BorrowableItem()
        borrowable_item.load_data({
            "item_id": self.item_id,
            "item_name": self.item_name,
            "item_type": self.item_type,
            "year": self.year,
            "number_owned": self.number_owned,
            "on_loan": self.on_loan,
        })
        self.data_manager._catalogue_data = [borrowable_item]

        # Save the updated catalogue data
        self.data_manager.save_catalogue()

        # Load the saved catalogue data from the file and verify its contents
        with open("test_save_catalogue_data.json", 'r') as saved_catalogue_file:
            saved_catalogue_data = json.load(saved_catalogue_file)
        
        # Verify the item details were saved correctly
        self.assertEqual(len(saved_catalogue_data), 1)
        self.assertEqual(saved_catalogue_data[0]["item_id"], self.item_id)
        self.assertEqual(saved_catalogue_data[0]["item_name"], self.item_name)
        self.assertEqual(saved_catalogue_data[0]["item_type"], self.item_type)
        self.assertEqual(saved_catalogue_data[0]["year"], self.year)
        self.assertEqual(saved_catalogue_data[0]["number_owned"], self.number_owned)
        self.assertEqual(saved_catalogue_data[0]["on_loan"], self.on_loan)

        # Restore original config path
        config.CATALOGUE_DATA = "data/catalogue.json"
