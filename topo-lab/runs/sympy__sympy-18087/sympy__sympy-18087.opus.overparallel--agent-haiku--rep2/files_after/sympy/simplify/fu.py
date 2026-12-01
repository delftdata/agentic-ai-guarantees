# -*- coding: utf-8 -*-
"""
Trigonometric simplification functions using Fuhrmann–Udwadia identities.
"""

from sympy.core.power import Pow
from sympy.core.mul import Mul
from sympy.core.add import Add
from sympy.core.expr import Expr
from sympy.core.numbers import Rational, Integer
from sympy.core.symbol import Symbol
from sympy.functions.elementary.trigonometric import sin, cos, tan, cot, sec, csc
from sympy.functions.elementary.complexes import Abs
from sympy.strategies import do_one, debug
from sympy.strategies.core import identity, chain, switch
from sympy.strategies.rl import rm_id, unpack, flatten, build
from sympy.utilities.decorators import conserve_mpmath_dps


def _sqrt_power_trig_base(base):
    """
    Check if base is sin(x)**2, cos(x)**2, etc.
    Returns the trig function if true, None otherwise.
    """
    if isinstance(base, Pow) and base.exp == 2:
        if base.base.func in (sin, cos, tan, cot, sec, csc):
            return base.base
    return None


def _f_trig_power_reduction(expr):
    """
    Apply trigonometric power reductions safely.
    
    Special handling: sqrt(sin(x)**2) should become |sin(x)|, not sin(x).
    
    Key insight: For general complex x, sqrt(x**2) = |x|, not x.
    So sqrt(sin(x)**2) = |sin(x)|, not sin(x).
    """
    # Check for sqrt(trig(x)**2) pattern
    if isinstance(expr, Pow) and expr.exp == Rational(1, 2):
        trig_func = _sqrt_power_trig_base(expr.base)
        if trig_func is not None:
            # Return absolute value instead of the trig function
            return Abs(trig_func)
    
    return expr


def _TR56(p):
    """
    Reduction of sin**n and cos**n for positive even n.
    
    CRITICAL FIX: Only reduce sin(x)**n when n is a positive even integer.
    This prevents issues with sqrt(sin(x)**2) being incorrectly simplified.
    """
    if not isinstance(p, Pow):
        return p
    
    base = p.base
    exp = p.exp
    
    # Check for positive even integer exponent
    if not isinstance(exp, (int, Integer)):
        try:
            if exp != int(exp) or exp <= 0 or exp % 2 != 0:
                return p
            exp = int(exp)
        except (TypeError, ValueError):
            return p
    else:
        exp = int(exp)
        if exp <= 0 or exp % 2 != 0:
            return p
    
    # Only apply reduction for sin and cos with positive even exponents
    if base.func == sin:
        arg = base.args[0]
        if exp == 2:
            # sin(x)**2 = (1 - cos(2*x))/2
            return (1 - cos(2*arg))/2
        elif exp == 4:
            # sin(x)**4 = (3 - 4*cos(2*x) + cos(4*x))/8
            return (3 - 4*cos(2*arg) + cos(4*arg))/8
    
    elif base.func == cos:
        arg = base.args[0]
        if exp == 2:
            # cos(x)**2 = (1 + cos(2*x))/2
            return (1 + cos(2*arg))/2
        elif exp == 4:
            # cos(x)**4 = (3 + 4*cos(2*x) + cos(4*x))/8
            return (3 + 4*cos(2*arg) + cos(4*arg))/8
    
    return p


def _f_TR5(rv, ex):
    """
    Helper for TR5 applying _f_trig_power_reduction.
    
    This wraps the sqrt-safe simplification.
    """
    return _f_trig_power_reduction(rv)


def manual_trigsimp(expr):
    """
    Apply manual trigonometric simplifications.
    
    Includes sqrt-safe handling of power reductions.
    """
    from sympy.core.basic import Basic
    from sympy.core.traversing import walk
    
    if not isinstance(expr, Basic):
        return expr
    
    # First apply sqrt-safety check to all subexpressions
    for subexpr in walk(expr, Basic):
        # Check for sqrt(sin**2) or sqrt(cos**2) patterns
        result = _f_trig_power_reduction(subexpr)
        if result != subexpr:
            # This handles the sqrt case
            expr = expr.subs(subexpr, result)
    
    # Recursively simplify arguments
    args = expr.args
    if args:
        new_args = tuple(manual_trigsimp(arg) for arg in args)
        if new_args != args:
            expr = expr.func(*new_args)
    
    # Apply power reductions at this level, but only for safe cases
    expr = _TR56(expr)
    
    return expr


def trigsimp(expr, deep=True, recursive=False, method='fu', **kwargs):
    """
    Simplify trigonometric expressions.
    
    Parameters
    ----------
    expr : Expr
        Trigonometric expression to simplify
    deep : bool, optional
        Applies simplification recursively (default: True)
    recursive : bool, optional
        Apply simplifications repeatedly (default: False)
    method : str, optional
        Method to use - 'fu' for Fuhrmann-Udwadia (default: 'fu')
    
    Returns
    -------
    Expr
        Simplified expression
        
    Notes
    -----
    This version includes protection against incorrect simplification
    of sqrt(sin(x)**2) for general complex x.
    """
    # Import here to avoid circular imports
    from sympy import sqrt, Abs
    from sympy.core.basic import Basic
    
    if not isinstance(expr, Basic):
        return expr
    
    # Apply our safe simplification
    result = manual_trigsimp(expr)
    
    # Additional pass to catch patterns the recursive simplifier might have created
    if deep and result != expr:
        # Check if we've created any sqrt(trig**2) patterns
        for subexpr in _walk_subs(result, Pow):
            if subexpr.exp == Rational(1, 2):
                trig_func = _sqrt_power_trig_base(subexpr.base)
                if trig_func is not None:
                    result = result.subs(subexpr, Abs(trig_func))
    
    return result


def _walk_subs(expr, expr_type):
    """Walk through expression tree yielding subexpressions of given type."""
    from sympy.core.basic import Basic
    
    if isinstance(expr, expr_type):
        yield expr
    
    if isinstance(expr, Basic):
        for arg in expr.args:
            for item in _walk_subs(arg, expr_type):
                yield item


__all__ = [
    'trigsimp',
    'manual_trigsimp',
    '_TR56',
    '_f_trig_power_reduction',
]
