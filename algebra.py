"""Algebraic helpers and logarithm utilities."""
import math
from spurs.constants import MathConstants as mc


class Algebra:
    """Reserved for future algebraic operations."""
    pass


class Logarithms:
    """Logarithms backed by Python's numerically robust math functions."""
    def log(self, x, base):
        if base <= 0 or base == 1:
            raise ValueError("base must be positive and different from 1")
        return math.log(x, base)

    def ln(self, x):
        return math.log(x)

    def ilog(self, x, base):
        """Return the integer exponent if x is an exact positive power of base."""
        if not isinstance(x, int) or not isinstance(base, int):
            raise TypeError("x and base must be integers")
        if x < 1 or base < 2:
            raise ValueError("x must be positive and base must be at least 2")
        exponent = 0
        while x % base == 0:
            x //= base
            exponent += 1
        return exponent if x == 1 else None

    def log2(self, x):
        return math.log2(x)

    def log10(self, x):
        return math.log10(x)

    def log1p(self, x, terms=100):
        """Compute log(1+x) accurately; terms is retained for API compatibility."""
        if terms < 1:
            raise ValueError("terms must be positive")
        return math.log1p(x)
