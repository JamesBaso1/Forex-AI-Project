import unittest

class TestBasicOperations(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(2 + 3, 5)

    def test_subtraction(self):
        self.assertEqual(10 - 4, 6)

    def test_multiplication(self):
        self.assertEqual(3 * 4, 12)

if __name__ == "__main__":
    unittest.main()