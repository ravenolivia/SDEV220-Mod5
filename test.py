import unittest

from my_sum import sum
from fractions import Fraction


class TestSum(unittest.TestCase):
    def test_list_int(self):
        """
        Test that it can sum a list of integers
        """
        data = [1, 2, 3]
        result = sum(data)
        self.assertEqual(result, 6)
        
    def test_list_fraction(self):
        """
        Test that it can sum a list of fractions
        """
        data = [Fraction(1, 4), Fraction(1, 4), Fraction(2, 5)]
        result = sum(data)
        self.assertEqual(result, 1)

if __name__ == "__main__":
    unittest.main()
    
""" At the top of the test results, a . indicates a passing test,
while an F indicates a failing test. There is also a summary at 
the bottom that shows how many tests were runa and how many
failed. If a test fails, the traceback is printed to help you 
find the problem. It indicates an error type and the location of
the error. """