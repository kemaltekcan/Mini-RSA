"""Tests for the core functions. Run from the project folder:  python -m pytest

They pass once you implement numtheory.py and rsa.py. Add your own tests.
Python's built-in pow is used here only to CHECK your functions.
"""

import random

import numtheory as nt
import rsa


def test_gcd_and_bezout():
    assert nt.gcd(252, 198) == 18
    g, s, t = nt.extended_gcd(252, 198)
    assert g == 18 and s * 252 + t * 198 == 18


def test_mod_inverse():
    assert nt.mod_inverse(3, 7) == 5
    assert nt.mod_inverse(17, 3120) == pow(17, -1, 3120)


def test_mod_pow():
    assert nt.mod_pow(7, 222, 11) == 5
    assert nt.mod_pow(2, 100, 39) == 16
    rng = random.Random(1)
    for _ in range(100):
        b, e, m = rng.randrange(10 ** 6), rng.randrange(10 ** 6), rng.randrange(2, 10 ** 6)
        assert nt.mod_pow(b, e, m) == pow(b, e, m)


def test_primality():
    assert nt.is_prime_trial(97) and not nt.is_prime_trial(91)
    assert nt.fermat_test(341, [2])          # 341 = 11 * 31 fools base 2
    assert not nt.fermat_test(341, [3])
    assert nt.fermat_test(561, [2, 5, 7])    # 561 = 3 * 11 * 17 is a Carmichael number


def test_encoding():
    assert rsa.encode("HELP") == [7041115]
    assert rsa.decode(rsa.encode("HELLO WORLD")) == "HELLO WORLD"


def test_roundtrip_and_signature():
    public, private = rsa.make_keys(10007, 10009, 65537)
    blocks = rsa.encode("DISCRETE MATH")
    assert rsa.decrypt(rsa.encrypt(blocks, public), private) == blocks
    assert rsa.verify(blocks, rsa.sign(blocks, private), public)
