# Design document (Week 12, 1–2 pages)
Team: P3D

Members: Kemal Tekcan 240717037

Project: Mini RSA

## 1. The problem in your own words
The program builds an RSA key pair from two primes p and q. First it computes n = p·q and φ = (p-1)(q-1), and then it finds d as the modular inverse of e modulo φ. The public key (n, e) is used to encrypt, and the private key (n, d) is used to decrypt. A signature is made with the private key and checked with the public key, which shows that the message really comes from the owner of the private key.

## 2. Data structures
Keys are stored as tuples: the public key is (n, e) and the private key is (n, d). A tuple is immutable, so a key cannot be changed by accident, and it can be unpacked easily into two numbers. The message is stored as a list of integer blocks produced by `encode`, because the number of blocks depends on the message length and their order must be kept for decryption.

## 3. Algorithms
Algorithm 1, fast modular exponentiation (mod_pow): start with result = 1 and base = b mod m. While e > 0: if e is odd, set result = (result · base) mod m; then set base = (base · base) mod m, and set e = e // 2. When the loop ends, return result. Every number stays below m², so b^e is never computed.

`gcd(a, b)` finds the greatest common divisor by repeating: replace (a, b) with (b, a%b) until b is 0, then return a.

`extended_gcd(a, b)` runs the same steps as gcd, but it also keeps the numbers s and t so that at the end s·a + t·b equals gcd(a, b). It returns the tuple (g, s, t), where g = gcd(a, b).

`mod_inverse(a, m)` calls `extended_gcd(a, m)`. If the gcd is not equal to 1, there is no inverse and it raises an error; otherwise it returns s mod m.

## 4. Theory to check
1. We check that (d · e) mod φ equals 1.
2. We cannot test every M, so we test many random values of M (plus 0, 1 and n − 1) and compare the decrypted result with the original M.
3. We run the Fermat test on 341 and 561 and show that it says "probably prime" although they are composite.

## 5. Test plan
We test each function with small examples whose answers we can check by hand. For example, `gcd(252, 198)` must return 18, and `mod_inverse(3, 7)` must return 5 because 3 · 5 = 15 ≡ 1 (mod 7). We also test a tiny RSA with p = 3, q = 11, e = 3, where d = 7, and check that M = 4 is encrypted and then decrypted back to 4.

## 6. Work split and plan
I am working alone, so I do all the tasks myself. Plan: by 18 December I will finish `is_prime_trial` and `fermat_test`; by 19 December `rsa.py` (keys, encryption, decryption, signature); by 19 December the tests and experiments; by 20 December the report and README.

## 7. Status of the draft
`gcd`, `extended_gcd`, `mod_inverse` and `mod_pow` already run, and 3 of the 6 tests pass. Still missing: `is_prime_trial`, `fermat_test` and all of `rsa.py`.