"""P3 · Mini RSA: keys, encoding, encryption, decryption and signatures.

Text encoding (Rosen §4.6 style): A=00, B=01, ..., Z=25, space=26. Group the text in
blocks of 4 characters, pad the last block with spaces, and read each block as one
8-digit number: "HELP" -> 07041115 = 7041115. Every block must be smaller than n.
"""

from __future__ import annotations

import numtheory as nt


def make_keys(p: int, q: int, e: int) -> tuple[tuple[int, int], tuple[int, int]]:
    """Return (public key (n, e), private key (n, d)) with d the inverse of e mod (p-1)(q-1)."""
   
    n = p * q 
    phi = (p - 1) * (q - 1)
    d = nt.mod_inverse(e, phi)

    return (n, e), (n, d)


def encode(text: str) -> list[int]:
    """Text (capital letters and spaces) -> list of block numbers."""
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ "
    blocks = []
    while len(text) % 4 != 0:
        text = text + " "


    for i in range(0, len(text), 4):
        blok = text[i:i+4]
        result = 0

        for letter in blok:
            result = result * 100 + alphabet.index(letter)
    
        blocks.append(result)
    return blocks


    


def decode(blocks: list[int]) -> str:
    """List of block numbers -> text (remove the padding spaces at the end)."""
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ "
    text = ""

    for block in blocks:
        part = ""

        for i in range(0, 4, 1):
            letter = alphabet[block % 100]
            part = letter + part
            block = block // 100

        text = text + part
    return text.rstrip()


def encrypt(blocks: list[int], public_key: tuple[int, int]) -> list[int]:
    """C = M^e mod n for every block M."""
    n, e = public_key
    result = []

    for block in blocks:
        result.append(nt.mod_pow(block, e, n))
    return result


def decrypt(blocks: list[int], private_key: tuple[int, int]) -> list[int]:
    """M = C^d mod n for every block C."""
    n, d = private_key
    result = []

    for block in blocks:
        result.append(nt.mod_pow(block, d, n))
    return result


def sign(blocks: list[int], private_key: tuple[int, int]) -> list[int]:
    """A signature: every block raised to d mod n."""

    n, d = private_key
    result = []
    
    for block in blocks:
         result.append(nt.mod_pow(block, d, n))
    return result
    


def verify(blocks: list[int], signature: list[int], public_key: tuple[int, int]) -> bool:
    """True if raising the signature to e mod n gives back the message blocks."""

    n, e = public_key
    result = []

    for block in signature:
        result.append(nt.mod_pow(block, e, n))
    return (result == blocks)


# --- extensions (optional) ------------------------------------------------------

def decrypt_crt(blocks: list[int], p: int, q: int, d: int) -> list[int]:
    """(a) Decrypt modulo p and modulo q separately and combine with the CRT."""
    raise NotImplementedError("decrypt_crt")
