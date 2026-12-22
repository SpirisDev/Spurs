"""Basic arithmetic, number theory, and discrete mathematics."""
from numbers import Integral


class Basic:
    def add2(self, x: float, y: float): return x + y
    def sub2(self, x: float, y: float): return x - y
    def mul2(self, x: float, y: float): return x * y
    def div2(self, x: float, y: float): return x / y
    def mod2(self, x: float, y: float): return x % y
    def idiv2(self, x: int, y: int): return x // y


class MultiopBasic:
    def add(self, *args: float): return sum(args)
    def sub(self, *args: float):
        self._require_args(args)
        result = args[0]
        for value in args[1:]: result -= value
        return result
    def mul(self, *args: float):
        result = 1
        for value in args: result *= value
        return result
    def div(self, *args: float):
        self._require_args(args)
        result = args[0]
        for value in args[1:]: result /= value
        return result
    def mod(self, *args: float):
        self._require_args(args)
        result = args[0]
        for value in args[1:]: result %= value
        return result
    def idiv(self, *args: int):
        self._require_args(args)
        result = args[0]
        for value in args[1:]: result //= value
        return result
    @staticmethod
    def _require_args(args):
        if not args: raise ValueError("at least one value is required")


class GeneralBasic:
    def pow(self, x: float, y: int): return x ** y
    def root(self, x: float, y: int):
        if y == 0: raise ValueError("root degree cannot be zero")
        if x < 0 and isinstance(y, Integral) and y % 2:
            return -((-x) ** (1 / y))
        return x ** (1 / y)
    def gcd(self, x: int, y: int):
        x, y = abs(x), abs(y)
        while y: x, y = y, x % y
        return x
    def lcm(self, x: int, y: int):
        if x == 0 or y == 0: return 0
        return abs((x // self.gcd(x, y)) * y)
    def prime_factors(self, n: int):
        if n < 1: raise ValueError("n must be a positive integer")
        factors = []
        while n % 2 == 0:
            factors.append(2); n //= 2
        d = 3
        while d * d <= n:
            while n % d == 0:
                factors.append(d); n //= d
            d += 2
        if n > 1: factors.append(n)
        return factors
    def divisors(self, n: int):
        if n < 1: raise ValueError("n must be a positive integer")
        return [d for d in range(1, n + 1) if n % d == 0]
    def is_prime(self, n: int):
        if n < 2: return False
        if n == 2: return True
        if n % 2 == 0: return False
        d = 3
        while d * d <= n:
            if n % d == 0: return False
            d += 2
        return True


class DiscreteMaths:
    @staticmethod
    def _validate_n_r(n, r=None):
        if not isinstance(n, Integral) or n < 0: raise ValueError("n must be a non-negative integer")
        if r is not None and (not isinstance(r, Integral) or r < 0 or r > n):
            raise ValueError("r must be an integer between 0 and n")
    def fact(self, n: int):
        self._validate_n_r(n)
        result = 1
        for value in range(2, n + 1): result *= value
        return result
    def perm(self, n: int, r: int):
        self._validate_n_r(n, r)
        result = 1
        for value in range(n - r + 1, n + 1): result *= value
        return result
    def comb(self, n: int, r: int):
        self._validate_n_r(n, r)
        r = min(r, n - r)
        result = 1
        for i in range(1, r + 1): result = result * (n - r + i) // i
        return result
    def perm_rep(self, n: int, r: int):
        self._validate_n_r(n, r)
        return n ** r
    def comb_rep(self, n: int, r: int):
        self._validate_n_r(n, r)
        if n == 0: return 1 if r == 0 else 0
        return self.comb(n + r - 1, r)
    def pair_count(self, n):
        self._validate_n_r(n)
        return n * (n - 1) // 2
    def fibonacci(self, n):
        self._validate_n_r(n)
        a, b = 0, 1
        for _ in range(n): a, b = b, a + b
        return a
