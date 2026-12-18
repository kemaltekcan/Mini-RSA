import time
import matplotlib.pyplot as plt
import numtheory as nt

pairs = [(1009, 1013), (10007, 10009), (100003, 100019), (1000003, 1000033)]

digits = []
times = []

for p, q in pairs:
    n = p * q
    t0 = time.perf_counter()
    nt.factor_trial(n)
    elapsed = time.perf_counter() - t0
    digits.append(len(str(n)))
    times.append(elapsed)
    print(f"n = {n} ({len(str(n))} digits): {elapsed:.4f} s")

plt.plot(digits, times, marker="o")
plt.yscale("log")
plt.xlabel("Number of digits of n")
plt.ylabel("Time of factor_trial (seconds, log scale)")
plt.title("Trial division time vs. size of n = p*q")
plt.grid(True)
plt.savefig("factor_times.png")
plt.show()