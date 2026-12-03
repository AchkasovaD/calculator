import pytest

from src.calculator import add, div, mul


def test_add():
    assert add(2, 3) == 5


def test_mul():
    assert mul(2, 3) == 6
    assert mul(-2, 3) == -6
    assert mul(0, 5) == 0


def test_div():
    assert div(10, 2) == 5


def test_div_zero():
    with pytest.raises(ValueError):
        div(1, 0)
