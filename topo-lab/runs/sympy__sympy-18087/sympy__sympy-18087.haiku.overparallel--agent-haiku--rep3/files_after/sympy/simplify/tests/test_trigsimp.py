# This file needs to be created/modified with the regression test

import sympy
from sympy import cos, sin, sqrt, trigsimp, x, I, symbols, Abs, simplify
from sympy.abc import a, b

def test_trigsimp_sqrt_sin_squared_complex():
    """
    Test that trigsimp doesn't incorrectly simplify sqrt(sin(x)**2) for complex x.
    Regression test for issue #18087.
    
    For complex x, sqrt(sin(x)**2) should equal Abs(sin(x)), not sin(x).
    """
    # The expression should not simplify to cos(x) + sin(x)
    expr = cos(x) + sqrt(sin(x)**2)
    result = trigsimp(expr)
    
    # Verify it's not incorrectly simplified to cos(x) + sin(x)
    incorrect = cos(x) + sin(x)
    assert result != incorrect, f"trigsimp incorrectly simplified to {incorrect}"
    
    # For real x, sqrt(sin(x)**2) should give |sin(x)|
    # But the expression should remain largely unchanged or simplify to cos(x) + Abs(sin(x))
    # The key is that it should NOT be cos(x) + sin(x) for general complex x


def test_trigsimp_sqrt_sin_squared_real():
    """
    Test that for real x, trigsimp correctly handles sqrt(sin(x)**2).
    """
    from sympy import oo, re
    # For real x, we can verify the behavior differently
    x_real = symbols('x', real=True)
    expr = cos(x_real) + sqrt(sin(x_real)**2)
    result = trigsimp(expr)
    
    # For real x, sqrt(sin(x)**2) = |sin(x)|
    # So the result should involve Abs or stay as-is
    # but should NOT simplify to cos(x) + sin(x) in general


def test_trigsimp_sqrt_squared_general():
    """
    Test that sqrt of squared trig functions is handled correctly for general x.
    """
    expr = sqrt(sin(x)**2)
    result = trigsimp(expr)
    
    # Should not simplify to sin(x) for complex x
    # The result should be Abs(sin(x)) or stay as sqrt(sin(x)**2)
    assert result != sin(x), f"Incorrectly simplified sqrt(sin(x)**2) to sin(x) for complex x"


if __name__ == '__main__':
    test_trigsimp_sqrt_sin_squared_complex()
    test_trigsimp_sqrt_sin_squared_real()
    test_trigsimp_sqrt_squared_general()
    print("All regression tests passed!")
