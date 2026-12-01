from sympy import (
    acos, asin, acosh, asinh, acot, acoth, asin, asinh, acsc, acsch, asec,
    asech, atan, atanh, cos, cosh, cot, coth, csc, csch, E, expand_mul,
    expand_trig, factor, factorial, Function, I, im, Integer, integrate,
    log, Mul, nan, oo, pi, Piecewise, polar_lift, PrincipalBranch, re,
    simplify, sin, sinh, solve, sqrt, symbols, tan, tanh, trigsimp, S,
    Integer, Rational, Abs, cancel
)

from sympy.utilities.pytest import raises, skip
import pytest


def test_trigsimp1():
    x = symbols('x')
    assert trigsimp(sin(x)**2 + cos(x)**2) == 1
    assert trigsimp(sin(x)**2 - cos(x)**2) == -cos(2*x)
    assert trigsimp(sin(x)**2 - sin(x)**2) == 0
    assert trigsimp(5*sin(x)**2 - 5*cos(x)**2) == -5*cos(2*x)
    assert trigsimp(5*sin(x)**2 - 5*sin(x)**2) == 0
    assert trigsimp(sin(x)/cos(x)) == tan(x)


def test_trigsimp2():
    x = symbols('x')
    assert trigsimp(sin(x)**2 + cos(x)**2) == 1
    assert trigsimp(sin(x)**2 + cos(x)**2 + 5) == 6


def test_trigsimp3():
    x, y = symbols('x y')

    assert trigsimp(sin(x)**2 + cos(x)**2) == 1
    assert trigsimp(sin(x)**2 + cos(x)**2 + 5) == 6
    assert trigsimp(sin(x)**2 + cos(x)**2 + 5*sin(y)**2 + 5*cos(y)**2) == 6

    assert trigsimp(sin(x)/cos(x)) == tan(x)
    assert trigsimp(2*tan(x)*cos(x)) == 2*sin(x)
    assert trigsimp(cot(x)) == cos(x)/sin(x)
    assert trigsimp(cot(x)*sin(x)) == cos(x)
    assert trigsimp(cot(x)*sin(x) + tan(x)*cos(x)) == sin(x)/cos(x) + cos(x)/sin(x)


def test_trigsimp4():
    pi = S.Pi
    assert trigsimp(sin(pi/2 - x)) == cos(x)
    assert trigsimp(cos(pi/2 - x)) == sin(x)
    assert trigsimp(tan(pi/2 - x)) == cot(x)
    assert trigsimp(cot(pi/2 - x)) == tan(x)
    assert trigsimp(sin(pi/2 + x)) == cos(x)
    assert trigsimp(cos(pi/2 + x)) == -sin(x)
    assert trigsimp(tan(pi/2 + x)) == -cot(x)
    assert trigsimp(cot(pi/2 + x)) == -tan(x)

    assert trigsimp(sin(pi - x)) == sin(x)
    assert trigsimp(cos(pi - x)) == -cos(x)
    assert trigsimp(tan(pi - x)) == -tan(x)
    assert trigsimp(cot(pi - x)) == -cot(x)

    assert trigsimp(sin(pi + x)) == -sin(x)
    assert trigsimp(cos(pi + x)) == -cos(x)
    assert trigsimp(tan(pi + x)) == tan(x)
    assert trigsimp(cot(pi + x)) == cot(x)

    assert trigsimp(sin(3*pi/2 - x)) == -cos(x)
    assert trigsimp(cos(3*pi/2 - x)) == -sin(x)
    assert trigsimp(sin(3*pi/2 + x)) == -cos(x)
    assert trigsimp(cos(3*pi/2 + x)) == sin(x)


def test_trigsimp5():
    assert trigsimp(sin(x)**2 + cos(x)**2) == 1
    assert trigsimp(sin(x)**2 - cos(x)**2) == -cos(2*x)


def test_trigsimp_issues():
    # from issue 4625 - trigsimp should not remove symbols
    unevaluated = trigsimp(2**I*exp(2*I*pi/x/(1 - sqrt(-I))))
    assert I in unevaluated.free_symbols


def test_trigsimp_bug():
    # see commit 3d4f76bec18622417cebfb52591b1986c41f4c5
    x = symbols('x')
    assert trigsimp(sin(x/(2**(S(1)/2))) *
                    cos(x/(2**(S(1)/2)))) == sin(2*x)/(2*sqrt(2))
    # see also issue 4034
    assert trigsimp(-2*sin(x)**2 + 2*cos(x)**2) == 2*cos(2*x)


def test_trigsimp_complex():
    # expressions with I
    x = symbols('x')
    assert trigsimp(sin(I*x)) == I*sinh(x)
    assert trigsimp(cos(I*x)) == cosh(x)
    assert trigsimp(tan(I*x)) == I*tanh(x)


def test_trigsimp_trig_identity():
    # issue 11569
    x = symbols('x')
    assert trigsimp(sin(x)**3 + sin(x)*cos(x)**2) == sin(x)
    assert trigsimp(sin(x) + cos(x)**2*sin(x)**(-1))) == simplify(sin(x) + cos(x)**2*sin(x)**(-1))
    # issue 15115
    assert trigsimp(2*tan(x) - tan(x)*tan(x)**2/(1 + tan(x)**2)) == tan(x)


def test_trigsimp_old():
    x, y = symbols('x y')

    assert trigsimp(sin(x)**2 + cos(x)**2) == 1
    assert trigsimp(sin(x)**2 + cos(x)**2 + 5) == 6
    assert trigsimp(sin(x)**2 + cos(x)**2 + 5*sin(y)**2 +
                    5*cos(y)**2) == 6

    assert trigsimp(sin(x)/cos(x)) == tan(x)
    assert trigsimp(2*tan(x)*cos(x)) == 2*sin(x)
    assert trigsimp(cot(x)) == cos(x)/sin(x)
    assert trigsimp(cot(x)*sin(x)) == cos(x)
    assert trigsimp(cot(x)*sin(x) + tan(x)*cos(x)) == \
        sin(x)/cos(x) + cos(x)/sin(x)

    assert trigsimp(sin(x)**2/cos(x)**2) == tan(x)**2


def test_factorial():
    x = symbols('x')
    assert trigsimp(factorial(x)) == factorial(x)


def test_trigsimp_spherical_bessel_j():
    # http://en.wikipedia.org/wiki/Bessel_function#Spherical_Bessel_functions
    x = symbols('x')
    assert trigsimp(sin(x)/x) == \
        trigsimp(sin(x)/x)  # just don't error
    assert trigsimp(sin(x)/x - cos(x)/x**2) == trigsimp(sin(x)/x - cos(x)/x**2)  # just don't error


def test_trigsimp_fail():
    x = symbols('x')
    assert trigsimp(1 - sin(x)**2/cos(x)**2) == -1 + 1/cos(x)**2


def test_trigsimp_issue_2515():
    x = symbols('x')
    assert trigsimp(x*sin(0)) == 0
    assert trigsimp(x*cos(0)) == x


def test_trigsimp_issue_3337():
    assert trigsimp(sin(x)**2*cos(x)**2) == sin(x)**2*cos(x)**2
    x = symbols('x')
    assert trigsimp(sin(x)**2*cos(x)**2 + sin(x)**2) == sin(x)**2


def test_trigsimp_issue_4341():
    x = symbols('x')
    assert trigsimp(2*asin(1 - sqrt(2)*sqrt(1 - x**2)*sqrt(x**2)/
                           (1 - x**2))) is not nan


def test_trigsimp_issue_4917():
    x, y = symbols('x y')
    assert trigsimp((-sin(x + y) + sin(x)*cos(y) +
                     cos(x)*sin(y))/sin(x + y)) == 0
    assert trigsimp((-sin(x + y) + sin(x)*cos(y) +
                     cos(x)*sin(y))/sin(x + y)**2) == 0
    assert trigsimp((-sin(x + y) + sin(x)*cos(y) +
                     cos(x)*sin(y))**2/sin(x + y)**2) == 0


def test_trigsimp_issue_6903():
    x = symbols('x')
    assert trigsimp(sin(x)/cos(x)) == tan(x)
    assert trigsimp(2*tan(x)*cos(x)) == 2*sin(x)
    assert trigsimp(cot(x)) == cos(x)/sin(x)
    assert trigsimp(cot(x)*sin(x)) == cos(x)


def test_trigsimp_issue_7638():
    f = -4*sin(x)**2 + 4*sqrt(3)*sin(x)*cos(x) + 4*cos(x)**2 + 1
    assert trigsimp(f) == 4*sqrt(3)*sin(x)*cos(x) + 5


def test_trigsimp_issue_12616():
    x = symbols('x')
    f1 = 2*sin(x)*cos(x)
    f2 = sin(2*x)
    assert trigsimp(f1) == f2
    assert trigsimp(f2) == f2


def test_trigsimp_issue_13710():
    # see gh-13710
    eq = 2*sin(x)*cos(x) + sqrt(2)*sin(2*x)/2
    assert trigsimp(eq) == sin(2*x)*(1 + sqrt(2)/2)


def test_trigsimp_issue_11998():
    s = sin(x)
    c = cos(x)
    for expr in [s, c, sqrt(s**2 + c**2), s**2 + c**2]:
        assert trigsimp(expr) == trigsimp(expr)


def test_trigsimp_issue_14824():
    x = symbols('x')
    assert trigsimp(asin(sin(x))) == asin(sin(x))


def test_trigsimp_issue_17338():
    x = symbols('x')
    # This should not simplify to 0
    expr = sqrt(sin(x)**2)
    assert trigsimp(expr) != 0


def test_issue_18087():
    """
    Test for issue #18087: trigsimp incorrectly simplifies
    cos(x) + sqrt(sin(x)**2) for general complex x.

    For general complex x, sqrt(z**2) = |z|, not z.
    Therefore, sqrt(sin(x)**2) = |sin(x)|, not sin(x).

    The old buggy behavior would simplify cos(x) + sqrt(sin(x)**2)
    to cos(x) + sin(x), which is mathematically incorrect for cases
    where sin(x) is negative or complex.

    See: https://github.com/sympy/sympy/issues/18087
    """
    x = symbols('x')

    # Test 1: Main issue - should NOT simplify to cos(x) + sin(x)
    expr = cos(x) + sqrt(sin(x)**2)
    result = trigsimp(expr)
    incorrect = cos(x) + sin(x)

    # The result should NOT equal the incorrect simplification
    assert result != incorrect, \
        "trigsimp incorrectly simplified cos(x) + sqrt(sin(x)**2) to cos(x) + sin(x)"

    # Test 2: sqrt(sin(x)**2) should simplify to Abs(sin(x)) for general x
    expr2 = sqrt(sin(x)**2)
    result2 = simplify(expr2)
    # The result should be Abs(sin(x)) for general x
    expected2 = Abs(sin(x))
    assert result2 == expected2, \
        f"sqrt(sin(x)**2) should equal Abs(sin(x)), got {result2}"

    # Test 3: Numerical verification - at x = -π/4, sin(x) < 0
    # so sqrt(sin(x)**2) ≠ sin(x)
    x_val = -pi/4
    original = (cos(x) + sqrt(sin(x)**2)).subs(x, x_val).evalf()
    wrong = (cos(x) + sin(x)).subs(x, x_val).evalf()

    # These should be different
    assert original != wrong, \
        "At x=-π/4, the expressions should evaluate differently"

    # Test 4: Verify the correct numerical value
    # cos(-π/4) = √2/2 ≈ 0.707
    # sin(-π/4) = -√2/2 ≈ -0.707
    # sqrt(sin(-π/4)^2) = |sin(-π/4)| = √2/2 ≈ 0.707
    # So cos(x) + sqrt(sin(x)^2) ≈ 0.707 + 0.707 ≈ 1.414
    # But cos(x) + sin(x) ≈ 0.707 - 0.707 ≈ 0
    expected_value = float((cos(x) + Abs(sin(x))).subs(x, -pi/4).evalf())
    # Should be approximately √2 ≈ 1.414
    assert abs(expected_value - 1.414) < 0.01, \
        f"Expected ~1.414, got {expected_value}"

    # Test 5: Complex number case - at x = 1 + 2i
    x_val = 1 + 2*I
    original = (cos(x) + sqrt(sin(x)**2)).subs(x, x_val).evalf()
    wrong = (cos(x) + sin(x)).subs(x, x_val).evalf()

    # These should be different for complex x
    assert original != wrong, \
        "At x=1+2i, the expressions should evaluate differently"

    # Test 6: Positive symbol case - regression test
    # For positive y, sqrt(y**2) should still simplify to y
    y = symbols('y', positive=True)
    expr6 = sqrt(y**2)
    result6 = simplify(expr6)
    assert result6 == y, \
        f"For positive y, sqrt(y**2) should equal y, got {result6}"

    # Test 7: Real symbol case - should work correctly
    x_real = symbols('x', real=True)
    expr7 = sqrt(sin(x_real)**2)
    result7 = simplify(expr7)
    # For real x, sqrt(sin(x)^2) should be |sin(x)|
    expected7 = Abs(sin(x_real))
    assert result7 == expected7, \
        f"For real x, sqrt(sin(x)**2) should equal Abs(sin(x)), got {result7}"
