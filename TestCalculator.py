import unittest
from calculator import Calculator

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.cal = Calculator()

    def tearDown(self):
        del self.cal #to make each function independent

    def test_addition(self):
        self.assertEqual(self.cal.addition(4, 5), 9)

    def test_subtract(self):
        self.assertEqual(self.cal.subtract(10, 3), 7)

