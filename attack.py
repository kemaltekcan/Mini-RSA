import json
import numtheory as nt
import rsa

with open("data/rsa_data.json") as f:
    data = json.load(f)

weak = data["weak_key"]
n = weak["n"]
e = weak["e"]
c = weak["ciphertext"]

print(n, e, c)

p, q = nt.factor_trial(n)
phi = (p-1) * (q-1)
d = nt.mod_inverse(e, phi)
m = rsa.decrypt(c, (n, d))
print(rsa.decode(m))