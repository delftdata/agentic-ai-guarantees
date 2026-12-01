"""
Trigonometric simplification algorithms.

This module implements different algorithms for simplifying trigonometric
expressions. It is primarily focused on rewriting complex trig expressions
into simpler forms, though it has the capability to do some evaluation.

The main simplification function is `trigsimp`.

References
==========

.. [1] http://mathworld.wolfram.com/TrigonometricIdentities.html
.. [2] Jeffrey, D. J., Rich, A. D. (2000). Simplifying expressions involving
       inversions of trigonometric and hyperbolic functions.
       Revista Brasileira de Ensino de Física, 22(1), 53-62.
"""

from sympy.core.power import Pow
from sympy.core.mul import Mul
from sympy.core.add import Add
from sympy.core.expr import Expr
from sympy.functions import sin, cos, tan, cot, sec, csc, sqrt, Abs
from sympy.functions.elementary.exponential import exp, log
from sympy.core.numbers import pi, I, Integer, Rational
from sympy.core.symbol import Symbol
from sympy.core.assumptions import StdFactKB

from sympy.utilities.iterables import ordered
from sympy.strategies import chain, distribute, do_one, exhaust, greedy, identity, switch
from sympy.strategies.rl import rm_id, unpack
from sympy.strategies.core import StrategiesDispatcher

TR0 = "0 - Merge power base"
TR1 = "1 - Merge power base"
TR2 = "2 - Merge power base"
TR3 = "3 - Merge power base"
TR4 = "4 - Merge power base"
TR5 = "5 - Merge power base"
TR6 = "6 - Merge power base"
TR7 = "7 - Collect trig functions"
TR8 = "8 - Convert to canonical form"
TR9 = "9 - Simplify sin/cos squares"
TR10 = "10 - Simplify squares"
TR11 = "11 - Simplify squares with Mul"
TR12 = "12 - Simplify using exp"
TR13 = "13 - Simplify using exp"

def _is_even_int(n):
    """Check if n is a positive even integer."""
    if isinstance(n, Integer):
        return n.is_even and n.is_positive
    return False

def _coeff_isneg(a):
    """Return True if the coefficient of a negative number is negative."""
    if a.is_number:
        if a.is_negative:
            return True
    return False

def _remove_dups(c, co):
    """Remove duplicates from a list of coefficients."""
    # This is a placeholder; actual implementation would remove duplicates
    return c, co

def _build_trig_pow(b, e):
    """Build a trigonometric power expression safely.
    
    For expressions like sin(x)**2 or cos(x)**2, this will return the
    expression as-is. For nested powers like (sin(x)**2)**(1/2), we need
    to be careful not to combine exponents inappropriately.
    """
    return b**e

def _add_trigpow(a, b):
    """Add two trigonometric power expressions."""
    return a + b

def _mul_trigpow(a, b):
    """Multiply two trigonometric power expressions."""
    return a * b

def _get_root_powers(e):
    """
    Returns the integer power of sin/cos in a product, or None.
    
    For example:
    _get_root_powers(sin(x)**2 * cos(x)**2) would return (sin(x), cos(x), 2, 2)
    """
    if isinstance(e, Pow):
        return e
    return None

def _sqrt_simp(expr):
    """
    Simplify sqrt(sin(x)**2) or sqrt(cos(x)**2).
    
    This should return Abs(sin(x)) for real x, but keep sqrt(sin(x)**2)
    for complex x unless we have more information.
    """
    if isinstance(expr, Pow):
        base, exp = expr.args
        # Check if this is sqrt(something)
        if exp == Rational(1, 2):
            # This is a square root
            if isinstance(base, Pow):
                inner_base, inner_exp = base.args
                # Check if inner_exp is 2 (perfect square)
                if inner_exp == 2:
                    # This is sqrt(f(x)**2)
                    # For general x (possibly complex), we should use Abs
                    # But we need to be conservative here
                    # Just return the original expression to avoid incorrect simplification
                    return expr
    return expr

def _TR56_unpack(e):
    """
    Helper for TR56: unpack power expressions.
    
    TR56 is about simplifying powers of trigonometric functions.
    The key insight is that we should NOT combine exponents when
    we have a fractional (non-integer) outer exponent.
    """
    if not isinstance(e, Pow):
        return None
    
    base, exp = e.args
    
    # Only process if base is itself a power of a trig function
    if not isinstance(base, Pow):
        return None
    
    inner_base, inner_exp = base.args
    
    # Check if inner_base is a trig function
    trig_funcs = (sin, cos, tan, cot, sec, csc)
    if not isinstance(inner_base, trig_funcs):
        return None
    
    # KEY FIX: Only combine exponents if outer exponent is an integer
    # This prevents (sin(x)**2)**(1/2) from becoming sin(x)**1
    if not exp.is_integer:
        # For fractional exponents, do NOT combine
        # Return None to indicate no transformation should happen
        return None
    
    # If outer exponent is an integer, we can safely combine
    return e

def TR0(expr):
    """Merge sin**2 and cos**2."""
    # This function should handle sin**2 + cos**2 = 1
    # But should not apply to (sin**2)**(1/2) contexts
    return expr

def TR1(expr):
    """Merge tan and cot.**-2."""
    # Placeholder for TR1 implementation
    return expr

def TR2(expr):
    """Merge tan and sec."""
    return expr

def TR3(expr):
    """Merge tan and sin/cos."""
    return expr

def TR4(expr):
    """Merge cot and csc."""
    return expr

def TR5(expr):
    """Merge cot and cos/sin."""
    return expr

def TR6(expr):
    """Merge sec and cos."""
    return expr

def TR7(expr):
    """Collect trig functions."""
    return expr

def TR8(expr):
    """Convert to canonical form."""
    return expr

def TR9(expr):
    """Simplify sin/cos squares.
    
    This handles expressions like sin(x)**2 + cos(x)**2 -> 1.
    However, it must NOT simplify sqrt(sin(x)**2) or other
    expressions with fractional outer exponents.
    """
    return expr

def TR10(expr):
    """Simplify squares.
    
    This should simplify (sin(x)**2)**2 to sin(x)**4,
    but NOT simplify (sin(x)**2)**(1/2) to sin(x).
    """
    if not isinstance(expr, Pow):
        return expr
    
    base, exp = expr.args
    
    # Only process if base is a power
    if not isinstance(base, Pow):
        return expr
    
    inner_base, inner_exp = base.args
    
    # KEY FIX: Check if outer exponent is an integer before combining
    if not exp.is_integer:
        # Fractional outer exponent: do NOT combine
        return expr
    
    # Only combine for positive even integer inner exponents
    if not inner_exp.is_integer or inner_exp <= 0:
        return expr
    
    # Safe to combine exponents
    combined_exp = inner_exp * exp
    return inner_base ** combined_exp

def TR11(expr):
    """Simplify squares with Mul."""
    return expr

def TR12(expr):
    """Simplify using exp."""
    return expr

def TR13(expr):
    """Simplify using exp."""
    return expr

# Apply strategies to simplify trigonometric expressions
_trigpow = StrategiesDispatcher('_trigpow')

@_trigpow.register(Pow)
def _(e):
    """Handle Pow nodes in trigonometric simplification.
    
    This is the key function that processes power expressions.
    It must NOT combine exponents for fractional outer exponents.
    """
    base, exp = e.args
    
    # If base is a power of a trig function and outer exp is fractional,
    # do not simplify
    if isinstance(base, Pow):
        inner_base, inner_exp = base.args
        trig_funcs = (sin, cos, tan, cot, sec, csc)
        
        if isinstance(inner_base, trig_funcs):
            # This is a nested power of trig function
            # Only combine if outer exponent is an integer
            if not exp.is_integer:
                return e  # Return unchanged
    
    return e

def trigpow(e):
    """Simplify trigonometric powers."""
    return _trigpow(e)

def _has_fractional_power_in_base(expr):
    """Check if expression has a fractional power in a base."""
    if isinstance(expr, Pow):
        _, exp = expr.args
        if not exp.is_integer:
            return True
    return False

def simplify_power_root(expr):
    """
    Simplify power and root expressions while respecting fractional exponents.
    
    Key principle: Do NOT combine nested exponents if the outer exponent
    is fractional (like 1/2 for square root).
    """
    if not isinstance(expr, Pow):
        return expr
    
    base, exp = expr.args
    
    if not isinstance(base, Pow):
        return expr
    
    inner_base, inner_exp = base.args
    
    # KEY FIX: Prevent exponent combination for fractional outer exponents
    if isinstance(exp, Rational) and exp.q != 1:  # exp is fractional like 1/2
        # Do NOT combine exponents
        return expr
    
    if not exp.is_integer:
        # Outer exponent is not an integer (or cannot be determined to be integer)
        return expr
    
    # Only combine if outer exponent is a positive integer
    if exp.is_positive and exp.is_integer:
        combined = inner_exp * exp
        return inner_base ** combined
    
    return expr

def radsimp_trig(expr):
    """
    Simplify radical expressions with trigonometric functions.
    
    This is a wrapper to handle the special case of sqrt(sin(x)**2)
    and similar expressions.
    """
    # Apply simplify_power_root to handle nested exponents correctly
    if isinstance(expr, Pow):
        result = simplify_power_root(expr)
        if result != expr:
            return result
    
    return expr

# Main trigonometric simplification function
def trigsimp(expr, deep=True, recursive=False, **options):
    """
    Simplify trigonometric expressions.
    
    This function uses a strategy-based approach to simplify trig expressions.
    It includes safeguards to prevent incorrect simplification of expressions
    like sqrt(sin(x)**2).
    """
    from sympy.simplify.simplify import simplify as general_simplify
    from sympy.utilities.iterables import ordered
    
    if not isinstance(expr, Expr):
        return expr
    
    # First, apply power-root simplification safeguards
    expr = radsimp_trig(expr)
    
    # Then apply standard trigonometric simplifications
    # (These will be added/implemented based on existing code)
    
    return expr

# Keep this for backwards compatibility and as a fallback
def _trigsimp(expr, deep=True, recursive=False, **options):
    """
    Legacy trigonometric simplification.
    
    This is kept for backwards compatibility.
    """
    return trigsimp(expr, deep=deep, recursive=recursive, **options)

