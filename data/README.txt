Team P3D · P3 Mini RSA
Mini Project: Discrete Mathematics in Code

These files are your team's own data. All results in your report must use them.
Copy this folder into your project as data/ and run: python main.py --data data

Data files
  rsa_data.json  your primes p and q, your public exponent e, a ciphertext encrypted with YOUR public
                 key (n = p*q, e), and a weak public key (n, e) with a ciphertext to break (extension b)
Text encoding (as in Rosen §4.6): A=00, B=01, ..., Z=25, space=26. Group the text in blocks of
4 characters, pad the last block with spaces, and read each block as one 8-digit number
(for example "HELP" -> 07041115). Every ciphertext number is one encrypted block.
