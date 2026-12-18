"""P3 · Mini RSA: run every core task on a data folder.

    python main.py --data data_sample     # the sample data that comes with the starter
    python main.py --data data            # your team's data
"""

import argparse
import json
import random
from pathlib import Path

import numtheory as nt
import rsa


def task(title, fn, *args):
    print(f"\n=== {title} ===")
    try:
        fn(*args)
    except NotImplementedError as e:
        print(f"[TODO] not implemented yet: {e}")


def keys(d: dict):
    print(f"p = {d['p']} prime: {nt.is_prime_trial(d['p'])}")
    print(f"q = {d['q']} prime: {nt.is_prime_trial(d['q'])}")
    (n, e), (_, dd) = rsa.make_keys(d["p"], d["q"], d["e"])
    print(f"n = {n}, e = {e}, d = {dd}")
    print(f"check d*e mod (p-1)(q-1) = {dd * e % ((d['p'] - 1) * (d['q'] - 1))}")


def decrypt_given(d: dict):
    public, private = rsa.make_keys(d["p"], d["q"], d["e"])
    print("plaintext:", rsa.decode(rsa.decrypt(d["ciphertext"], private)))


def roundtrip(d: dict):
    public, private = rsa.make_keys(d["p"], d["q"], d["e"])
    n = public[0]
    rng = random.Random(0)
    msgs = [rng.randrange(n) for _ in range(1000)]
    ok = rsa.decrypt(rsa.encrypt(msgs, public), private) == msgs
    print(f"decryption returns 1000 random messages M < n: {ok}")


def own_message_and_signature(d: dict):
    public, private = rsa.make_keys(d["p"], d["q"], d["e"])
    message = "HELLO FROM KEMAL"
    blocks = rsa.encode(message)
    cipher = rsa.encrypt(blocks, public)
    print("encrypted:", cipher)
    print("decrypted:", rsa.decode(rsa.decrypt(cipher, private)))
    sig = rsa.sign(blocks, private)
    print("signature valid:", rsa.verify(blocks, sig, public))


def fermat(_d: dict):
    for n in (341, 561, 1105, 97):
        print(n, "trial division:", nt.is_prime_trial(n), " Fermat base 2:", nt.fermat_test(n, [2]))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", default="data_sample", help="data folder (default: data_sample)")
    data = json.loads((Path(ap.parse_args().data) / "rsa_data.json").read_text())
    task("Key generation", keys, data)
    task("Decrypt the ciphertext in your data", decrypt_given, data)
    task("Theory check: decryption returns every message", roundtrip, data)
    task("Encrypt and sign your own message", own_message_and_signature, data)
    task("Theory check: the Fermat test and pseudoprimes", fermat, data)


if __name__ == "__main__":
    main()
