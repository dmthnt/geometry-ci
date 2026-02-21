import pytest
from app.math_utils import average

def test_average_normal():
    assert average([1, 2, 3, 4]) == 2.5

def test_average_single():
    assert average([5]) == 5

def test_average_empty():
    with pytest.raises(ValueError):
        average([])
