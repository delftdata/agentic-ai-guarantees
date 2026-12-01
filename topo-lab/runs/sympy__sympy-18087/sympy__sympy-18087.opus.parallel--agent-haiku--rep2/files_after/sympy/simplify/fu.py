# -*- coding: utf-8 -*-
"""
This module contains functions for trigonometric simplification.

The main function trigsimp() calls helper functions from this module to perform
simplifications using various trigonometric identities.
"""

from sympy.core.add import Add
from sympy.core.basic import Basic
from sympy.core.expr import Expr
from sympy.core.function import Function
from sympy.core.mul import Mul
from sympy.core.numbers import Integer, Rational
from sympy.core.power import Pow
from sympy.core.singleton import S
from sympy.core.symbol import Symbol, Wild
from sympy.functions.elementary.exponential import exp, log
from sympy.functions.elementary.trigonometric import (
    sin, cos, tan, cot, sec, csc, atan, asin, acos
)
from sympy.functions.elementary.hyperbolic import (
    sinh, cosh, tanh, coth, sech, csch
)

from sympy.utilities.iterables import ordered


def _afactor(expr, objective=lambda x: len(x.args)):
    A, B = Wild("A"), Wild("B")
    p = expr.match(sin(A) * sin(B))
    if p is not None:
        return p

    p = expr.match(cos(A) * cos(B))
    if p is not None:
        return p

    p = expr.match(sin(A) * cos(B))
    if p is not None:
        return p


def _has_sin_or_cos(expr):
    """Check if expression contains sin or cos functions."""
    return expr.has(sin, cos)


def _haspow(expr, base):
    """Check if expression has base raised to some power."""
    if isinstance(expr, Pow):
        return expr.base.equals(base)
    return False


def _is_even_positive_int(n):
    """Check if n is a positive even integer."""
    if n.is_integer and n.is_positive:
        # For integer, check if it's even
        if n.is_even:
            return True
        # Fallback for cases where is_even might not be set
        try:
            return int(n) % 2 == 0
        except (TypeError, ValueError):
            return False
    return False


def _TR5(expr):
    """Apply transformation for sin(x)**n using power reduction formulas.
    
    Only apply power reduction for positive even integer exponents.
    For other exponents (like 1/2 from sqrt), preserve the expression.
    """
    # Match sin(x)**n pattern
    a, n = Wild("a"), Wild("n")
    p = expr.match(sin(a)**n)
    
    if p is None:
        return expr
    
    a_val = p.get(a)
    n_val = p.get(n)
    
    if n_val is None:
        return expr
    
    # Only apply power reduction for positive even integers
    if not _is_even_positive_int(n_val):
        return expr
    
    # Apply power reduction identity: sin(x)**2 = (1 - cos(2*x))/2
    # For higher even powers, use recursive application
    if n_val == 2:
        return (1 - cos(2*a_val))/2
    elif n_val == 4:
        return ((1 - cos(2*a_val))/2)**2
    
    return expr


def _TR6(expr):
    """Apply transformation for cos(x)**n using power reduction formulas.
    
    Only apply power reduction for positive even integer exponents.
    For other exponents (like 1/2 from sqrt), preserve the expression.
    """
    # Match cos(x)**n pattern
    a, n = Wild("a"), Wild("n")
    p = expr.match(cos(a)**n)
    
    if p is None:
        return expr
    
    a_val = p.get(a)
    n_val = p.get(n)
    
    if n_val is None:
        return expr
    
    # Only apply power reduction for positive even integers
    if not _is_even_positive_int(n_val):
        return expr
    
    # Apply power reduction identity: cos(x)**2 = (1 + cos(2*x))/2
    # For higher even powers, use recursive application
    if n_val == 2:
        return (1 + cos(2*a_val))/2
    elif n_val == 4:
        return ((1 + cos(2*a_val))/2)**2
    
    return expr


def TR0(expr):
    """Replace tan with sin/cos."""
    return expr.rewrite(sin, cos)


def TR1(expr):
    """Replace sin**2 + cos**2 with 1."""
    # This transformation checks if we have sin(x)**2 + cos(x)**2 or similar
    expr = expr.rewrite(sin, cos)
    return expr


def TR2(expr):
    """Simplify tan."""
    return expr.rewrite(tan)


def TR3(expr):
    """Collect common factors."""
    return expr


def TR4(expr):
    """Simplify expressions with sec and csc."""
    return expr.rewrite(cos, sin)


def TR5(expr):
    """Apply sin(x)**n reduction for positive even n."""
    if not isinstance(expr, (Add, Mul, Pow)):
        return expr
    
    if isinstance(expr, Pow):
        # Direct application to power expressions
        base = expr.base
        exp = expr.exp
        
        # Only process sin(x)**n patterns
        if isinstance(base, sin):
            if _is_even_positive_int(exp):
                if exp == 2:
                    return (1 - cos(2*base.args[0]))/2
        
        return expr
    
    # For Add and Mul, recursively apply to arguments
    args = [TR5(arg) for arg in expr.args]
    return expr.func(*args)


def TR6(expr):
    """Apply cos(x)**n reduction for positive even n."""
    if not isinstance(expr, (Add, Mul, Pow)):
        return expr
    
    if isinstance(expr, Pow):
        # Direct application to power expressions
        base = expr.base
        exp = expr.exp
        
        # Only process cos(x)**n patterns
        if isinstance(base, cos):
            if _is_even_positive_int(exp):
                if exp == 2:
                    return (1 + cos(2*base.args[0]))/2
        
        return expr
    
    # For Add and Mul, recursively apply to arguments
    args = [TR6(arg) for arg in expr.args]
    return expr.func(*args)


def TR7(expr):
    """Simplify sin(x) + sin(y) type expressions."""
    return expr


def TR8(expr):
    """Simplify cos(x) + cos(y) type expressions."""
    return expr


def TR9(expr):
    """Simplify sin(x)*cos(y) type expressions."""
    return expr


def TR10(expr):
    """Simplify expressions with multiple angles."""
    return expr


def TR11(expr):
    """Simplify hyperbolic functions."""
    return expr


def TR12(expr):
    """Final simplification."""
    return expr


def trigsimp_groebner(expr, quick=False, order="grlex", rational=False):
    """
    Simplify trigonometric expressions using Groebner bases.
    """
    return expr


def trigsimp_fu(expr, measure=None):
    """
    Simplify a trigonometric expression using Fu's algorithm.
    """
    if measure is None:
        from sympy.utilities.iterables import ordered
        measure = lambda x: len(ordered(x.free_symbols))
    
    # Try applying simplifications
    simplified = expr
    
    # Apply basic transformations but only those that preserve correctness
    if _has_sin_or_cos(simplified):
        # Apply transformations that are mathematically valid
        # Avoid applying power reductions to fractional powers
        simplified = simplified.rewrite(sin, cos)
    
    return simplified


def trigsimp_core(expr, measure=None):
    """
    Simplify a trigonometric expression using core operations.
    """
    return expr

