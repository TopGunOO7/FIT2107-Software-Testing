import unittest
from src.bat_ui import BatUI
from unittest import mock
from src.data_mgmt import DataManager


class TestMainMenu(unittest.TestCase):
    def setUp(self):
        self.data_manager = DataManager()
        self.ui = BatUI(self.data_manager)
        
    @mock.patch("src.user_input.read_string")
    def test_when_choice_is_1_navigate_to_loan_item_screen(self, mock_read_string):
        """Test that selecting '1' moves the UI to the 'LOAN ITEM' screen."""
        mock_read_string.return_value = 1
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "LOAN ITEM")

    @mock.patch("src.user_input.read_string")
    def test_when_choice_is_2_navigate_to_return_item_screen(self, mock_read_string):
        """Test that selecting '2' moves the UI to the 'RETURN ITEM' screen."""
        mock_read_string.return_value = 2
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "RETURN ITEM")

    @mock.patch("src.user_input.read_string")
    def test_when_choice_is_3_navigate_to_search_for_patron_screen(self, mock_read_string):
        """Test that selecting '3' moves the UI to the 'SEARCH FOR PATRON' screen."""
        mock_read_string.return_value = 3
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "SEARCH FOR PATRON")

    @mock.patch("src.user_input.read_string")
    def test_when_choice_is_4_navigate_to_register_patron_screen(self, mock_read_string):
        """Test that selecting '4' moves the UI to the 'REGISTER PATRON' screen."""
        mock_read_string.return_value = 4
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "REGISTER PATRON")

    @mock.patch("src.user_input.read_string")
    def test_when_choice_is_5_navigate_to_access_makerspace_screen(self, mock_read_string):
        """Test that selecting '5' moves the UI to the 'ACCESS MAKERSPACE' screen."""
        mock_read_string.return_value = 5
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "ACCESS MAKERSPACE")
    
    @mock.patch("src.user_input.read_string")
    def test_when_choice_is_6_navigate_to_quit_screen(self, mock_read_string):
        """Test that selecting '6' moves the UI to the 'QUIT' screen."""
        mock_read_string.return_value = 6
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "QUIT")

    @mock.patch("src.user_input.read_string")
    def test_invalid_inputs_then_valid_choice_moves_to_loan_item_screen(self, mock_read_string):
        """Test that invalid inputs are handled and selecting '1' moves to 'LOAN ITEM'."""
        mock_read_string.side_effect = [10, -8, 0, "G", 0.55, 1]
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "LOAN ITEM")
