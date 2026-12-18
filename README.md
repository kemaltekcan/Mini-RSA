# P3 · Mini RSA (Team P3D)

Kemal Tekcan, 240717037. Course: Discrete Mathematics for Software Engineering.

An RSA implementation built from scratch: Euclid, extended Euclid, modular inverse, fast modular exponentiation, primality tests, key generation, text encoding, encryption, decryption, signatures, and an attack on a weak key.

## Quick start

```bash
python main.py --data data     # runs every core task on the team data
python -m pytest               # runs the tests
python attack.py               # breaks the weak key (extension b)
```

Requires Python 3.11+. Only the standard library is used (and matplotlib for plots).

## Files

| File | What it is |
| --- | --- |
| `main.py` | Runs all core tasks on a data folder. |
| `numtheory.py` | `gcd`, `extended_gcd`, `mod_inverse`, `mod_pow`, `is_prime_trial`, `fermat_test`, `factor_trial`. |
| `rsa.py` | `make_keys`, `encode`, `decode`, `encrypt`, `decrypt`, `sign`, `verify`. |
| `attack.py` | Factors the weak modulus by trial division, recovers d and decrypts the message. |
| `tests/test_rsa.py` | The instructor's tests. |
| `tests/test_theory.py` | My own theory tests: d · e ≡ 1 (mod φ) and the encrypt/decrypt round trip. |
| `data/` | Team P3D data (`rsa_data.json`). |
| `docs/` | Design document, AI use declaration, contribution form, report outline. |

## Text encoding

A = 00, B = 01, …, Z = 25, space = 26. Blocks of 4 characters, the last block padded with spaces; each block is read as one 8-digit number ("HELP" → 07041115 = 7041115).

## Results (team data P3D)

- p = 37057, q = 24407, e = 257, n = 904450199, d = 165394049
- Check: d · e mod (p − 1)(q − 1) = 1
- Decrypted ciphertext: **BITS AND BYTES**
- Weak key n = 47698337 is factored by trial division; the recovered message is **EULER WAS HERE**
- The Fermat test (base 2) is fooled by 341 = 11 · 31 and 561 = 3 · 11 · 17
- Timing of trial division: 7 digits 0.0002 s, 9 digits 0.0014 s, 11 digits 0.0161 s, 13 digits 0.1645 s (about 10 times more for every 2 extra digits)

## Theory checks (tests)

- d · e ≡ 1 (mod (p − 1)(q − 1)) → `test_d_times_e`
- Decryption returns every M: 1000 random values plus 0, 1 and n − 1 → `test_roundtrip_random`
- Fermat test fooled by 341 and 561 → `test_primality` (instructor's test) and `main.py` output

## Extensions

- Done: (b) breaking the weak key (attack.py), timing experiment (plot_times.py, factor_times.png)
- Not done: (a) CRT decryption, (c) Miller–Rabin

## AI use

Declared in `docs/ai_use_declaration.md`.