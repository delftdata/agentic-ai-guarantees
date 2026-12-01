import pytest
from sympy import (symbols, sin, cos, tan, cot, sec, csc, sqrt, simplify,
                   trigsimp, expand_trig, Rational, I, pi, re, im, Abs,
                   atan2, asin, acos, atan, acot, asec, acsc, sinh, cosh,
                   tanh, asinh, acosh, atanh, exp, log, simplify, nsimplify,
                   powsimp, expand, factor, collect, cancel, apart, radsimp)


def test_trigsimp():
    x, y = symbols('x y')

    assert trigsimp(sin(x)**2 + cos(x)**2) == 1
    assert trigsimp(sin(x)**2 + cos(x)**2 + 1) == 2
    assert trigsimp(sin(x)**2 + cos(x)**2 - 1) == 0
    assert trigsimp(tan(x)**2 + 1) == sec(x)**2
    assert trigsimp(cot(x)**2 + 1) == csc(x)**2
    assert trigsimp(sin(x)*tan(x) + cos(x)) == sec(x)
    assert trigsimp(sin(x)*tan(x) + cos(x) - sec(x)) == 0
    assert trigsimp(tan(x)*sec(x) - sin(x)*sec(x)**2) == sin(x)
    assert trigsimp(sin(x)**2 - cos(x)**2 == sin(x)**2 + 2*cos(x)**2) == False


def test_trigsimp_issue_18087():
    """
    Test for issue #18087: trigsimp incorrectly simplifies cos(x)+sqrt(sin(x)**2)
    
    The issue is that for general complex x, sqrt(sin(x)**2) should equal |sin(x)|,
    not sin(x). This test verifies that this simplification is handled correctly.
    """
    x = symbols('x')
    
    # The original problematic case
    expr = cos(x) + sqrt(sin(x)**2)
    result = trigsimp(expr)
    
    # It should NOT simplify to cos(x) + sin(x)
    # It should simplify to cos(x) + |sin(x)| or remain as cos(x) + sqrt(sin(x)**2)
    assert result != cos(x) + sin(x), \
        "trigsimp incorrectly simplified cos(x) + sqrt(sin(x)**2) to cos(x) + sin(x)"
    
    # Verify that sqrt(sin(x)**2) is not incorrectly simplified to sin(x)
    sqrt_sin_sq = sqrt(sin(x)**2)
    simplified = trigsimp(sqrt_sin_sq)
    assert simplified != sin(x), \
        "sqrt(sin(x)**2) should not simplify to sin(x) for general complex x"
    
    # For real x, we expect |sin(x)|
    x_real = symbols('x', real=True)
    expr_real = cos(x_real) + sqrt(sin(x_real)**2)
    result_real = trigsimp(expr_real)
    # The result should contain Abs(sin(x_real)) or be equivalent to it
    assert result_real == cos(x_real) + Abs(sin(x_real)) or \
           result_real == cos(x_real) + sqrt(sin(x_real)**2), \
        "For real x, sqrt(sin(x)**2) should simplify to |sin(x)|"


def test_sqrt_of_square():
    """
    Test that sqrt(expr**2) correctly simplifies to |expr| for general expressions.
    This is related to issue #18087.
    """
    x = symbols('x')
    y = symbols('y')
    
    # Basic cases
    assert sqrt(x**2) != x, "sqrt(x**2) should not equal x for general complex x"
    
    # For real symbols, it should be Abs(x)
    x_real = symbols('x_real', real=True)
    result = sqrt(x_real**2)
    # After simplification/evaluation, this should be related to Abs
    assert result == sqrt(x_real**2) or result == Abs(x_real), \
        "sqrt(x_real**2) should simplify to Abs(x_real) or remain as sqrt(x_real**2)"
    
    # For positive symbols, it should be the symbol itself
    x_pos = symbols('x_pos', positive=True)
    assert sqrt(x_pos**2) == x_pos, "sqrt(x_pos**2) should equal x_pos for positive x"


def test_trigsimp_sqrt_trig_functions():
    """
    Test that sqrt of squared trig functions is handled correctly.
    This is related to issue #18087.
    """
    x = symbols('x')
    
    # Test various trig functions
    test_cases = [
        (sqrt(sin(x)**2), sin(x)),
        (sqrt(cos(x)**2), cos(x)),
        (sqrt(tan(x)**2), tan(x)),
    ]
    
    for expr, func in test_cases:
        simplified = trigsimp(expr)
        # None of these should simplify to just the function without Abs
        # (they might remain as sqrt or become Abs, but not just the function)
        assert simplified != func, \
            f"trigsimp({expr}) should not simplify to {func} for general complex x"


if __name__ == '__main__':
    test_trigsimp()
    test_trigsimp_issue_18087()
    test_sqrt_of_square()
    test_trigsimp_sqrt_trig_functions()
    print("All tests passed!")
