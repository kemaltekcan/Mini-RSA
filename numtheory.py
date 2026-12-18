"""P3 · Mini RSA: number theory functions, written by you.

Python's pow(b, e, m) and pow(a, -1, m) may be used ONLY in tests, to check your results.
"""

from __future__ import annotations


def gcd(a: int, b: int) -> int:
    """The Euclidean algorithm (Rosen §4.3)."""

    if b == 0:
        return a
    
    while True:
        a, b = b, a % b
        if (b == 0):
            return a


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    """Return (g, s, t) with g = gcd(a, b) = s*a + t*b (Bézout coefficients)."""

    s_a, t_a = 1, 0
    s_b, t_b = 0, 1

    while b != 0:
        q = a // b
        a, b = b, a % b
        s_a, s_b = s_b, s_a - (q * s_b)
        t_a, t_b = t_b, t_a - (q * t_b)

    return (a, s_a, t_a)


def mod_inverse(a: int, m: int) -> int:
    """The inverse of a modulo m, as a number in 0..m-1. Raise ValueError if gcd(a, m) != 1."""
    (g, s, t) = extended_gcd(a, m)
    if g != 1:
        raise ValueError("no inverse exists.")

    return s % m




def mod_pow(b: int, e: int, m: int) -> int:
    """b**e mod m by repeated squaring (Rosen §4.2), without computing b**e."""
    result = 1
    base = b % m

    while e != 0:
      
        if e % 2 == 1:
            result = (result * base) % m
       
        base = (base**2) % m

        e = (e // 2)
    return result
    

def is_prime_trial(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d = d + 1
    return True


def fermat_test(n: int, bases: list[int]) -> bool:
    """True if b**(n-1) ≡ 1 (mod n) for every base b in bases ("probably prime").

    Pseudoprimes such as 341 and Carmichael numbers such as 561 fool this test.
    """
    for b in bases:
        if mod_pow(b, n-1, n) != 1:
            return False
    return True

# --- extensions (optional) ------------------------------------------------------

def factor_trial(n: int) -> tuple[int, int]:
    """(b) Factor n = p*q by trial division."""

    d = 2
    while d * d <= n:
        if n % d == 0:
            return d, n // d
        d = d + 1
    return n, 1


def miller_rabin(n: int, bases: list[int]) -> bool:
    """(c) The Miller-Rabin test."""
    raise NotImplementedError("miller_rabin")
