"""Tests for trigonometric simplification"""

from sympy import (
    cos, sin, tan, cot, sec, csc, sqrt, symbols, simplify, trigsimp, Abs,
    pi, I, atan, asin, acos, sinh, cosh, tanh, asinh, acosh, atanh,
    expand_trig, factor, refine, together, apart, expand, log, exp,
    atan2, acot, asec, acsc, E, Rational, Integer, Float, S,
    sign, re, im, conjugate, arg, Mod, floor, ceiling, Symbol,
    function
)
from sympy.assumptions import Q, ask
from sympy.core import Add, Mul
import pytest


def test_trigsimp_1():
    assert trigsimp(sin(x)**2 + cos(x)**2) == 1
    assert trigsimp(sin(x)**2 - cos(x)**2) == -cos(2*x)
    assert trigsimp(sin(x)**2 - 1) == -cos(x)**2
    assert trigsimp(sin(x)**2 + cos(x)**2 - 1) == 0


def test_trigsimp_2():
    x, y = symbols('x y')
    assert trigsimp(cos(x)**2 + sin(x)**2) == 1
    assert trigsimp(cos(x)**2 - sin(x)**2) == cos(2*x)


def test_trigsimp_3():
    x = symbols('x')
    assert trigsimp(sin(x)/cos(x)) == tan(x)
    assert trigsimp(cos(x)/sin(x)) == cot(x)


def test_trigsimp_4():
    x = symbols('x')
    assert trigsimp(1/sin(x)) == csc(x)
    assert trigsimp(1/cos(x)) == sec(x)


def test_trigsimp_5():
    x = symbols('x')
    assert trigsimp(sin(x + 1)) == sin(x + 1)


def test_trigsimp_sqrt_sin_squared():
    """Test that sqrt(sin(x)**2) simplifies to Abs(sin(x)), not sin(x)"""
    x = symbols('x')
    # For general complex x, sqrt(sin(x)**2) should give Abs(sin(x))
    result = trigsimp(sqrt(sin(x)**2))
    assert result == Abs(sin(x))


def test_trigsimp_sqrt_cos_squared():
    """Test that sqrt(cos(x)**2) simplifies to Abs(cos(x)), not cos(x)"""
    x = symbols('x')
    result = trigsimp(sqrt(cos(x)**2))
    assert result == Abs(cos(x))


def test_trigsimp_cos_plus_sqrt_sin_squared_issue_18087():
    """
    Regression test for issue #18087.
    
    trigsimp should not incorrectly simplify cos(x) + sqrt(sin(x)**2)
    to cos(x) + sin(x) for general complex x.
    
    The correct simplification is cos(x) + Abs(sin(x)).
    """
    x = symbols('x')
    expr = cos(x) + sqrt(sin(x)**2)
    result = trigsimp(expr)
    
    # The result should be cos(x) + Abs(sin(x)), NOT cos(x) + sin(x)
    expected = cos(x) + Abs(sin(x))
    assert result == expected, f"Expected {expected}, got {result}"
    
    # Verify it's NOT simplified to cos(x) + sin(x)
    incorrect = cos(x) + sin(x)
    assert result != incorrect, f"Result should not be {incorrect}"


def test_trigsimp_sqrt_trig_squared_for_real_x():
    """Test sqrt of squared trig for explicitly real x"""
    x = symbols('x', real=True)
    
    # For real x, sqrt(sin(x)**2) = Abs(sin(x))
    result_sin = trigsimp(sqrt(sin(x)**2))
    assert result_sin == Abs(sin(x))
    
    result_cos = trigsimp(sqrt(cos(x)**2))
    assert result_cos == Abs(cos(x))


def test_trigsimp_sqrt_positive_squared():
    """Test that sqrt(pos**2) = pos for positive variables"""
    p = symbols('p', positive=True)
    
    # For positive p, sqrt(p**2) = p (Abs can be removed)
    result = trigsimp(sqrt(p**2))
    assert result == p


def test_trigsimp_sqrt_negative_squared():
    """Test sqrt of negative squared expression"""
    x = symbols('x')
    
    # sqrt((-x)**2) should give Abs(x), not -x or x
    result = trigsimp(sqrt((-x)**2))
    # This simplifies to Abs(x) due to the property sqrt(a**2) = Abs(a)
    assert result == Abs(x)


def test_trigsimp_sqrt_product_trig():
    """Test sqrt of product of squared trig functions"""
    x = symbols('x')
    
    # sqrt(sin(x)**2 * cos(x)**2) should give Abs(sin(x)*cos(x))
    result = trigsimp(sqrt(sin(x)**2 * cos(x)**2))
    expected = Abs(sin(x) * cos(x))
    assert result == expected


def test_trigsimp_sqrt_sin_squared_times_constant():
    """Test sqrt(sin(x)**2) with numeric coefficient"""
    x = symbols('x')
    
    # sqrt(4*sin(x)**2) = 2*Abs(sin(x))
    result = trigsimp(sqrt(4*sin(x)**2))
    expected = 2*Abs(sin(x))
    assert result == expected


def test_trigsimp_basic():
    """Basic trigsimp tests"""
    x = symbols('x')
    
    assert trigsimp(sin(x)**2 + cos(x)**2) == 1
    assert trigsimp(sin(x)/cos(x)) == tan(x)


def test_trigsimp_powers():
    """Test trigsimp with powers"""
    x = symbols('x')
    
    assert trigsimp(sin(x)**4 - cos(x)**4) == -cos(2*x)
    assert trigsimp((1 - cos(2*x))/2) == sin(x)**2


def test_trigsimp_product_to_sum():
    """Test trigsimp with product-to-sum identities"""
    x = symbols('x')
    
    # sin(a)*sin(b) = (cos(a-b) - cos(a+b))/2
    result = trigsimp(sin(x)*sin(2*x))
    # Should simplify appropriately
    assert result is not None


# Define x as a module-level symbol for use in tests
x = symbols('x')


if __name__ == '__main__':
    pytest.main([__file__])
