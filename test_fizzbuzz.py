# test_fizzbuzz.py

import unittest
from fizzbuzz import fizzbuzz

class TestFizzBuzz(unittest.TestCase):
    def test_hello_world_baseline(self):
        self.assertEqual(fizzbuzz(1), "1")

if __name__ == "__main__":
    unittest.main()
