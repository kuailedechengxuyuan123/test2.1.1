# test_math_functions.py
import pytest  # 导入 pytest
from math_functions import calculate


def test_calculate_basic():
    assert calculate(3, 5) == 8
    assert calculate(-3, 5) == -8
    assert calculate(0, 5) == 0


def test_calculate_boundary():
    assert calculate(10 ** 18, 10 ** 18) == 2 * 10 ** 18

    # 使用 pytest.approx() 来比较浮点数
    assert calculate(0.1, -0.2) == pytest.approx(0.3)

    assert calculate(0, 0) == 0


def test_calculate_mixed():
    assert calculate(10, -5) == 15
    assert calculate(-10, -5) == -5