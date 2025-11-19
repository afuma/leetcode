import pytest
from solution import Solution

sol = Solution()

def test_roman_to_int_1():
    assert sol.romanToInt("I") == 1

def test_roman_to_int_2():
    assert sol.romanToInt("II") == 2

def test_roman_to_int_3():
    assert sol.romanToInt("III") == 3

def test_roman_to_int_4():
    assert sol.romanToInt("IV") == 4

def test_roman_to_int_5():
    assert sol.romanToInt("V") == 5

# CAS PARTICULIERS