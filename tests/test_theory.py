import numtheory as nt
import rsa
import random


def test_d_times_e():
    p, q, e = 37057, 24407, 257
    public, private = rsa.make_keys(p, q, e)
    n, d = private
    phi = (p-1) * (q-1)
    assert (d * e) % phi == 1


def test_roundtrip_random():
    p, q, e = 37057, 24407, 257
    public, private = rsa.make_keys(p, q, e)
    n, d = private
    rng = random.Random(1)
    messages = [0, 1, n-1]
    for _ in range(1000):
        messages.append(rng.randrange(n))
    for m in messages:
        c = nt.mod_pow(m, e, n)
        assert nt.mod_pow(c, d, n) == m