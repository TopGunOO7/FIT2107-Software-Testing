import unittest

from src.business_logic import can_use_makerspace


'''
Feasible paths:
1: 135->148->150->151->153->154->161->164
2: 135->148->150->151->153->155->156->161->164
3: 135->148->150->151->153->155->157->158->159->161->164
4: 135->148->150->151->153->155->157->158->159->161->162->164
'''

class TestCanUseMakerspace(unittest.TestCase):

    def test_patron_type_error(self):
        # Test path: 135->148->150->151->153->154->161->164
        # Patron type is "ERROR", should return False
        result = can_use_makerspace(-1, 0, True)
        self.assertFalse(result)  # Expected result: False

    def test_elderly_or_minor_patron(self):
        # Test path: 135->148->150->151->153->155->156->161->164
        # Patron is either "Elderly" or "Minor", should return False
        result = can_use_makerspace(17, 0, True)
        self.assertFalse(result)  # Expected result: False

    def test_no_outstanding_fees_and_adult_patron(self):
        # Test path: 135->148->150->151->153->155->157->158->159->161->164
        # Patron is an adult (neither "Elderly" nor "Minor"), no outstanding fees, should return True
        result = can_use_makerspace(30, 0, True)
        self.assertTrue(result)  # Expected result: True

    def test_outstanding_fees_and_adult_patron(self):
        # Test path: 135->148->150->151->153->155->157->158->159->161->162->164
        # Patron is an adult (neither "Elderly" nor "Minor"), has outstanding fees, should return False
        result = can_use_makerspace(30, 30, True)
        self.assertFalse(result)  # Expected result: False
