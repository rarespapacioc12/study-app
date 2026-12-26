# #region solutie
import numpy as np
import matplotlib.pyplot as plt

k = np.arange(1, 1001)                    # aruncarea la care pică primul 6
prob = (5 / 6) ** (k - 1) / 6             # restul, sub 10^-79, este neglijabil
castig = 2.0 ** (k - 1)

def bev(valori):
    return np.exp(np.sum(prob * np.log(valori)))

def pret_maxim(w):
    """αw, unde BEV[(1-α)w + X] = w; prin bisecție după α în [0, 1]."""
    a, b = 0.0, 1.0
    while b - a > 1e-13:
        alfa = (a + b) / 2
        if bev((1 - alfa) * w + castig) > w:
            a = alfa
        else:
            b = alfa
    return a * w

print("BEV[X] =", round(bev(castig), 6))
averi = [50, 100, 1_000, 10_000, 100_000, 1_000_000]
preturi = [pret_maxim(w) for w in averi]
for w, c in zip(averi, preturi):
    print(f"w = {w:>9}: α = {c / w:.4f}, preț maxim = {c:.2f} ruble")

plt.loglog(averi, preturi, "o-")
plt.xlabel("averea inițială w")
plt.ylabel("prețul maxim αw")
plt.grid(True)
plt.show()
# #endregion
