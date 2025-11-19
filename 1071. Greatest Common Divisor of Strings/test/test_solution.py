import pytest
from src.solution import Solution

sol = Solution()

def test_1():
    assert sol.gcdOfStrings("ABCABC", "ABC") == "ABC"

def test_2():
    assert sol.gcdOfStrings("ABABAB", "ABAB") == "AB"

def test_3():
    assert sol.gcdOfStrings("LEET", "CODE") == ""

def test_4():
    assert sol.gcdOfStrings("ABAB", "CODE") == ""

def test_5():
    assert sol.gcdOfStrings("ABCDEF", "ABC") == ""

def test_6():
    assert sol.gcdOfStrings("ABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHIJKLMNOPQRSTUVWXYZQJXZKMPVYWTBAOHNRLIEGDSCUFABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHIJKLMNOPQRSTUVWXYZ", "ABCDEFGHIJKLMNOPQRSTUVWXYZZYXWVUTSRQPONMLKJIHGFEDCBAABCDEFGHIJKLMNOPQRSTUVWXYZ") == ""

