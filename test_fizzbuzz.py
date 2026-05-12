# test_fizzbuzz.py

#import unittest
#from fizzbuzz import fizzbuzz

#class TestFizzBuzz(unittest.TestCase):
    #def test_hello_world_baseline(self):
        #self.assertEqual(fizzbuzz(1), "1")

#if __name__ == "__main__":
    #unittest.main()

import unittest
from fizzbuzz import fizzbuzz

class TestFizzBuzz(unittest.TestCase):
    def test_returns_string_of_number_for_1(self):
        self.assertEqual(fizzbuzz(1), "1")

    def test_returns_fizz_for_3(self):
        self.assertEqual(fizzbuzz(3), "Fizz")

if __name__ == "__main__":
    unittest.main()


