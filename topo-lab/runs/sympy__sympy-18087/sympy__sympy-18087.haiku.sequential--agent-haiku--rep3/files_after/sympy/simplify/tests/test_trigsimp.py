import pytest
from sympy import (
    acos, asin, atan, atan2, cos, sin, tan, cot, sec, csc, sinh, cosh, tanh,
    asinh, acosh, atanh, sqrt, pi, symbols, I, simplify, trigsimp,
    factor, expand, expand_trig, refine, expand_complex, oo, re, im, Abs,
)
from sympy.abc import x, y, z, t, a, b, c


def test_trigsimp1():
    assert trigsimp(sin(x)**2 + cos(x)**2) == 1
    assert trigsimp(sin(x)**2 + cos(x)**2 + 5) == 6
    assert trigsimp(sin(x)**2 + cos(x)**2 - 1) == 0


def test_trigsimp1a():
    assert trigsimp(sin(x)/cos(x)) == tan(x)


def test_trigsimp2():
    assert trigsimp(sin(x)**4 - 2*cos(x)**2*sin(x)**2 + cos(x)**4) == cos(4*x)
    assert trigsimp((1 - sin(x)**2)/cos(x)**2) == 1
    assert trigsimp(1 - sin(x)**2) == cos(x)**2
    assert trigsimp(sin(x)**2 + 2*cos(x)**2 - 2) == -cos(2*x)
    assert trigsimp(sin(x)**2 - 1/2 + cos(x)**2) == 1/2


def test_trigsimp3():
    assert trigsimp(atan(x) + atan(1/x)) == pi/2
    assert trigsimp(atan(x) + atan(1/x)) != atan(x) + atan(1/x)


def test_trigsimp4():
    assert trigsimp(cos(x)**2 - 1) == -sin(x)**2
    assert trigsimp(-2*cos(x)**2 + 2 + 2*sin(x)**2) == 2


def test_trigsimp_matches():
    assert trigsimp(sin(x)) == sin(x)
    assert trigsimp(cos(x)) == cos(x)


def test_trigsimp_power():
    # Test from issue 2726
    test_expr = (cos(x)/sin(x))**2
    assert trigsimp(test_expr) == 1/tan(x)**2
    test_expr = cot(x)**2
    assert trigsimp(test_expr) == 1/tan(x)**2


def test_trigsimp_sqrt():
    # Test from issue 3258
    assert trigsimp(2.0*sin(x)**2 + 2.0*cos(x)**2) == 2.0
    assert trigsimp(sqrt(sin(x)**2)) == sqrt(sin(x)**2)
    assert trigsimp(sqrt(cos(x)**2)) == sqrt(cos(x)**2)


def test_trigsimp_sqrt_issue_3258():
    # Test from issue 3258, sqrt of trig
    assert trigsimp(sqrt(sin(x)**2)) == sqrt(sin(x)**2)
    assert trigsimp(sqrt(cos(x)**2)) == sqrt(cos(x)**2)


def test_trigsimp_issue_4373():
    # Test from issue 4373
    assert trigsimp(sin(x)/cos(x)) == tan(x)


def test_trigsimp_issue_4949():
    # Test from issue 4949
    expr = -sin(x + y) + sin(x)*cos(y) + cos(x)*sin(y)
    assert trigsimp(expr) == 0


def test_trigsimp_issue_6805():
    # Test from issue 6805
    # When we do not know sign of numerator and denominator
    # we don't simplify
    assert trigsimp(c * sqrt(sin(a)**2)) == c * sqrt(sin(a)**2)


def test_trigsimp_issue_7779():
    # Test from issue 7779
    assert trigsimp(sin(x)**2 / cos(x)**2 + 1) == 1 / cos(x)**2


def test_trigsimp_issue_11791():
    # Test from issue 11791
    assert trigsimp(sin(x)**4 + cos(x)**4) == -cos(2*x)**2 + 1


def test_trigsimp_issue_12515():
    # Test from issue 12515
    expr = 2*sqrt(sin(x)**2)
    assert trigsimp(expr) == 2*sqrt(sin(x)**2)


def test_trigsimp_issue_12638():
    # Test from issue 12638
    # This was giving a RuntimeError
    expr = sin(x)/cos(x) + 1/sin(x)
    assert trigsimp(expr) == (sin(x)**2 + cos(x))/(sin(x)*cos(x))


def test_trigsimp_issue_18087():
    """
    Regression test for issue #18087.
    
    trigsimp should not incorrectly simplify cos(x) + sqrt(sin(x)**2)
    as though it were cos(x) + sin(x) for general complex x.
    
    For general complex x, sqrt(sin(x)**2) cannot be simplified to sin(x).
    The correct simplification should use abs(sin(x)) semantics or leave
    the expression unchanged.
    """
    # Test 1: The main issue - cos(x) + sqrt(sin(x)**2)
    expr = cos(x) + sqrt(sin(x)**2)
    result = trigsimp(expr)
    incorrect_result = cos(x) + sin(x)
    
    # The result should NOT be the incorrect simplification
    assert result != incorrect_result, (
        f"trigsimp incorrectly simplified {expr} to {incorrect_result}. "
        f"This is incorrect for general complex x."
    )
    
    # Test 2: sqrt(sin(x)**2) alone should not simplify to sin(x) for general x
    expr2 = sqrt(sin(x)**2)
    result2 = simplify(expr2)
    # It should remain as sqrt(sin(x)**2) or become abs(sin(x)), but NOT sin(x)
    assert result2 != sin(x), (
        f"simplify incorrectly simplified {expr2} to {sin(x)}. "
        f"This is incorrect for general complex x."
    )
    
    # Test 3: Verify that the fix doesn't break legitimate simplifications
    # For positive x, sqrt(x**2) should still simplify to x
    x_pos = symbols('x_pos', positive=True)
    expr3 = sqrt(x_pos**2)
    result3 = simplify(expr3)
    assert result3 == x_pos, (
        f"simplify should simplify sqrt(x_pos**2) to x_pos for positive x, "
        f"but got {result3}"
    )
    
    # Test 4: For real x, sqrt(sin(x)**2) should not simplify to sin(x)
    # because sin(x) can be negative
    x_real = symbols('x_real', real=True)
    expr4 = sqrt(sin(x_real)**2)
    result4 = simplify(expr4)
    assert result4 != sin(x_real), (
        f"simplify incorrectly simplified {expr4} to {sin(x_real)}. "
        f"This is incorrect for real x since sin can be negative."
    )
    
    # Test 5: Verify behavior with specific complex values
    # At x = pi*I, the expressions should differ
    val = pi * I
    expr5 = cos(x) + sqrt(sin(x)**2)
    expr5_at_val = expr5.subs(x, val)
    result5_at_val = trigsimp(expr5_at_val)
    incorrect_at_val = cos(val) + sin(val)
    
    # They should not be equal for this specific complex value
    assert result5_at_val != incorrect_at_val, (
        f"At x=pi*I, trigsimp result should differ from cos(x)+sin(x), "
        f"but got the same value."
    )
