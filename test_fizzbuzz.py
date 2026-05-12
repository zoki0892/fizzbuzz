# test_fizzbuzz.py

import unittest
from fizzbuzz import fizzbuzz

class TestFizzBuzz(unittest.TestCase):
    def test_returns_string_of_number_for_1(self):
        self.assertEqual(fizzbuzz(1), "1")

    def test_returns_fizz_for_3(self):
        self.assertEqual(fizzbuzz(3), "Fizz")

    def test_returns_buzz_for_5(self):
        self.assertEqual(fizzbuzz(5), "Buzz")

    def test_returns_fizzbuzz_for_15(self):
        self.assertEqual(fizzbuzz(15), "FizzBuzz")

if __name__ == "__main__":
    unittest.main()




