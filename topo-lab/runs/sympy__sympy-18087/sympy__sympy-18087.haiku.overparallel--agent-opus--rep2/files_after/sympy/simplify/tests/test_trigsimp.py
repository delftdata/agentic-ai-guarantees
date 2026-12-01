from sympy import (
    symbols, sin, cos, sqrt, trigsimp, Symbol
)


def test_issue_18087():
    x = Symbol('x')
    expr = cos(x) + sqrt(sin(x)**2)
    assert trigsimp(expr) == expr
    assert trigsimp(expr) != cos(x) + sin(x)


def test_issue_18087_real():
    x = Symbol('x', real=True)
    expr = cos(x) + sqrt(sin(x)**2)
    # For real x, sqrt(sin(x)**2) == Abs(sin(x)), so it should not become sin(x)
    assert trigsimp(expr) != cos(x) + sin(x)
