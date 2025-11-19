import pytest
from solution import Solution

sol = Solution()

def test_1():
    assert sol.mergeAlternately("abc", "pqr") == "apbqcr"

def test_2():
    assert sol.mergeAlternately("ab", "pqrs") == "apbqrs"

def test_3():
    assert sol.mergeAlternately("abcd", "pq") == "apbqcd"