import unittest

from src.business_logic import can_borrow_carpentry_tool

'''
Let A be condition (fees_owed > 0)
Let B be condition (patron_age <= 18)
Let C be condition (patron_age >= 90)

Possible tests:
1: A = F, B = F, C = F, Outcome: T (Patron can borrow the tool)
2: A = F, B = F, C = T, Outcome: F (Patron is too old (Elderly)) 
3: A = F, B = T, C = F, Outcome: F (Patron is too young, (Minor))
4: A = T, B = F, C = F, Outcome: F (Patron owes fees)
5: A = T, B = F, C = T, Outcome: F (Patron owes fees and is too old (Elderly))
6: A = T, B = T, C = F, Outcome: F (Patron owes fees and is too young (Minor))
7: A = F, B = T, C = T, Outcome: F (Logically impossible as there is no age <= 18 and >=90 at the same time)
8: A = T, B = T, C = T, Outcome: F (Logically impossible as there is no age <= 18 and >=90 at the same time)

Possible optimal sets of tests using MC/DC:
- 1, 2, 3, 4

Set chosen:  (1, 2, 3, 4)
'''

class TestCanBorrowCarpentryTool(unittest.TestCase):
    
    # Test 1: A = F, B = F, C = F, Outcome = T
    # All conditions are false: No fees owed, patron age is between 18 and 90, has completed training.
    def test_f_f_f(self):
        self.assertTrue(can_borrow_carpentry_tool(30, 7, 0, True))  # patron_age = 30, length of loan = 7, no outstanding fees, carpentry training completed

    # Test 2: A = F, B = F, C = T, Outcome = F
    # The patron is too old, Elderly (patron_age >= 90)
    def test_f_f_t(self):
        self.assertFalse(can_borrow_carpentry_tool(90, 7, 0, True))  # patron_age = 90, length of loan = 7, no outstanding fees, carpentry training completed

    # Test 3: A = F, B = T, C = F, Outcome = F
    # The patron is too young, Minor (patron_age <= 18)
    def test_f_t_f(self):
        self.assertFalse(can_borrow_carpentry_tool(18, 7, 0, True))  # patron_age = 18, length of loan = 7, no outstanding fees, carpentry training completed

    # Test 4: A = T, B = F, C = F, Outcome = F
    # The patron owes fees (fees_owed > 0)
    def test_t_f_f(self):
        self.assertFalse(can_borrow_carpentry_tool(30, 7, 10, True))  # patron_age = 30, length of loan = 7, outstanding fees = 10, carpentry training completed
