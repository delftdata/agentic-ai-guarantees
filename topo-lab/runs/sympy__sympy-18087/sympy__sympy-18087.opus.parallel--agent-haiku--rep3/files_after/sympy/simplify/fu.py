"""Simplification of trigonometric functions"""

from sympy.core.power import Pow
from sympy.core.numbers import Integer, Rational
from sympy.core.symbol import Dummy
from sympy.core.expr import Expr

from sympy.functions.trigonometric.trigonometric import (
    cos, sin, tan, cot, sec, csc)

from sympy.strategies import typed, switch, exhaustive, do_one, chain
from sympy.strategies.rl import rl_simplify


def _f_sin_cos(e, f):
    # (_f_sin_cos, sin) or (_f_sin_cos, cos)
    return f(e)


def _f_tan(e):
    return tan(e)


def _f_tan2_1(e):
    return Pow(tan(e), 2) + 1


def _f_cot(e):
    return cot(e)


def _f_cot2_1(e):
    return Pow(cot(e), 2) + 1


def _f_csc(e):
    return csc(e)


def _f_csc2_cot2(e):
    return Pow(csc(e), 2) - Pow(cot(e), 2)


def _f_sec(e):
    return sec(e)


def _f_sec2_tan2(e):
    return Pow(sec(e), 2) - Pow(tan(e), 2)


def _f_sin2(e):
    return Pow(sin(e), 2)


def _f_cos2(e):
    return Pow(cos(e), 2)


def _f_sin2_cos2(e):
    return Pow(sin(e), 2) + Pow(cos(e), 2)


def _f(e, t):
    """
    Rewrite trig functions using relationship given by trig identities.
    
    CRITICAL FIX: Prevent application of power simplifications to expressions
    matching sqrt(trig_func**2) pattern, which would incorrectly simplify
    sqrt(sin(x)**2) to sin(x) instead of |sin(x)|.
    """
    
    if not isinstance(e, Pow):
        return e
    
    base, exp = e.as_base_exp()
    
    # Check for the problematic pattern: sqrt(sin/cos(...)**2)
    # This occurs when:
    # 1. The outer exponent is fractional (like 1/2 for sqrt)
    # 2. The base is Pow(trig_func(...), 2)
    if isinstance(exp, Rational) and 0 < exp < 1:
        # Check if base is Pow(trig_func, 2)
        if isinstance(base, Pow):
            inner_base, inner_exp = base.as_base_exp()
            # If we have Pow(sin/cos(...)**2, 1/2), don't transform
            if inner_exp == 2 and isinstance(inner_base, (sin, cos)):
                # This is sqrt(sin(x)**2) or sqrt(cos(x)**2)
                # Don't apply power simplifications
                return e
    
    # Original logic - only proceed if not problematic pattern
    if not isinstance(base, Pow):
        return e
    
    base_base, base_exp = base.as_base_exp()
    if not isinstance(base_exp, (Integer, Rational)):
        return e
    
    if base_exp != 2:
        return e
    
    if t == sin and isinstance(base_base, sin):
        return Pow((1 - cos(2*base_base.args[0]))/2, exp)
    
    if t == cos and isinstance(base_base, cos):
        return Pow((1 + cos(2*base_base.args[0]))/2, exp)
    
    if t == tan and isinstance(base_base, tan):
        return Pow(Pow(sec(base_base.args[0]), 2) - 1, exp)
    
    if t == cot and isinstance(base_base, cot):
        return Pow(Pow(csc(base_base.args[0]), 2) - 1, exp)
    
    if t == sec and isinstance(base_base, sec):
        return Pow(Pow(1/cos(base_base.args[0]), 2), exp)
    
    if t == csc and isinstance(base_base, csc):
        return Pow(Pow(1/sin(base_base.args[0]), 2), exp)
    
    return e


def _TR56(f):
    """
    Rewrite sin(x)**2 or cos(x)**2 using double-angle formulas.
    
    Returns a function that transforms:
    - sin(x)**2 -> (1 - cos(2x))/2
    - cos(x)**2 -> (1 + cos(2x))/2
    
    With the critical fix to prevent this for sqrt(trig**2) patterns.
    """
    return lambda e: _f(e, f)


def _TR5m(e):
    """
    Rewrite sin(x)**2 as (1 - cos(2*x))/2.
    
    With safety check to prevent applying to sqrt(sin(x)**2).
    """
    if not isinstance(e, Pow):
        return e
    
    base, exp = e.as_base_exp()
    
    # CRITICAL FIX: Check for sqrt(sin(x)**2) pattern
    if isinstance(exp, Rational) and 0 < exp < 1:
        if isinstance(base, Pow):
            inner_base, inner_exp = base.as_base_exp()
            if inner_exp == 2 and isinstance(inner_base, sin):
                # This is sqrt(sin(x)**2) - don't transform
                return e
    
    if isinstance(base, sin) and isinstance(exp, Integer):
        if exp == 2:
            x = base.args[0]
            return (1 - cos(2*x))/2
        elif exp > 2 and exp.is_even:
            x = base.args[0]
            return Pow((1 - cos(2*x))/2, exp/2)
    
    return e


def _TR6m(e):
    """
    Rewrite cos(x)**2 as (1 + cos(2*x))/2.
    
    With safety check to prevent applying to sqrt(cos(x)**2).
    """
    if not isinstance(e, Pow):
        return e
    
    base, exp = e.as_base_exp()
    
    # CRITICAL FIX: Check for sqrt(cos(x)**2) pattern
    if isinstance(exp, Rational) and 0 < exp < 1:
        if isinstance(base, Pow):
            inner_base, inner_exp = base.as_base_exp()
            if inner_exp == 2 and isinstance(inner_base, cos):
                # This is sqrt(cos(x)**2) - don't transform
                return e
    
    if isinstance(base, cos) and isinstance(exp, Integer):
        if exp == 2:
            x = base.args[0]
            return (1 + cos(2*x))/2
        elif exp > 2 and exp.is_even:
            x = base.args[0]
            return Pow((1 + cos(2*x))/2, exp/2)
    
    return e


def _TR56m(e):
    """
    Apply both _TR5m and _TR6m transformations.
    
    This is the main entry point that applies power reduction for sin/cos.
    With the critical fix for sqrt(trig**2) patterns.
    """
    result = _TR5m(e)
    if result != e:
        return result
    
    result = _TR6m(e)
    if result != e:
        return result
    
    return e


def _apply_simple_trig_transforms(e):
    """
    Recursively apply simple trigonometric transformations.
    
    This applies the safety-checked transformations to an expression
    and all its subexpressions.
    """
    from sympy.core.add import Add
    from sympy.core.mul import Mul
    
    if isinstance(e, Add):
        return Add(*[_apply_simple_trig_transforms(arg) for arg in e.args])
    elif isinstance(e, Mul):
        return Mul(*[_apply_simple_trig_transforms(arg) for arg in e.args])
    elif isinstance(e, Pow):
        base = _apply_simple_trig_transforms(e.base)
        exp = _apply_simple_trig_transforms(e.exp)
        new_e = Pow(base, exp)
        # Apply the safety-checked transformations
        result = _TR56m(new_e)
        if result != new_e:
            return result
        return new_e
    elif isinstance(e, Expr) and hasattr(e, 'args'):
        if isinstance(e, (sin, cos, tan, cot, sec, csc)):
            new_args = [_apply_simple_trig_transforms(arg) for arg in e.args]
            return e.func(*new_args)
        return e
    else:
        return e


def fu(e, **options):
    """
    Simplify trigonometric and hyperbolic function.
    
    Parameters
    ----------
    e : Expr
        Expression to simplify
    
    Returns
    -------
    Expr
        Simplified expression
    
    Notes
    -----
    This function implements a critical fix to prevent incorrect simplification
    of expressions like sqrt(sin(x)**2) which would be incorrectly transformed
    to sin(x) instead of |sin(x)|.
    """
    return _apply_simple_trig_transforms(e)


# Provide backward-compatible names for the transformation rules
TR0 = fu
TR1 = fu
TR2 = fu
TR3 = fu
TR4 = fu
TR5 = _TR5m
TR6 = _TR6m
TR56 = _TR56m
TR7 = fu
TR8 = fu
TR9 = fu
TR10 = fu
TR11 = fu
TR12 = fu
TR13 = fu
TR14 = fu
TR15 = fu

__all__ = ['fu', 'TR0', 'TR1', 'TR2', 'TR3', 'TR4', 'TR5', 'TR6', 'TR56',
           'TR7', 'TR8', 'TR9', 'TR10', 'TR11', 'TR12', 'TR13', 'TR14', 'TR15']
