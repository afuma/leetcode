import pytest
from solution import Solution

sol = Solution()

def test_1():
    assert sol.kidsWithCandies([2,3,5,1,3], 3) == [True,True,True,False,True] 

def test_2():
    assert sol.kidsWithCandies([4,2,1,1,2], 1) == [True,False,False,False,False] 

def test_3():
    assert sol.kidsWithCandies([12,1,12], 10) == [True,False,True] 