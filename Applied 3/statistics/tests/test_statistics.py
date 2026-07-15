import unittest

from src.statistics import *

class TestStatistics(unittest.TestCase):
    def test_something(self):
        self.assertTrue(True)

    def test_minimum(self):
        data = [-7,2,-4,3]
        minValue = minimum(data)
        self.assertEqual(-7, minValue)

    def test_sum(self):
        data = [0,1,2,3]
        sumValue = sum(data)
        self.assertEqual(6, sumValue)

    def test_mean(self):
        data = [1,2,3,4,5]
        meanValue = mean(data)
        self.assertEqual(3, meanValue)
    
    def test_minimum(self):
        data = [-7,-2,0,2,4]
        minValue = minimum(data)
        self.assertEqual(-7, minValue)

    def test_maximum(self):
        data = [-7,-2,0,2,4]
        maxValue = maximum(data)
        self.assertEqual(4, maxValue)

    

        