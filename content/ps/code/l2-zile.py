# #region solutie
import numpy as np
import matplotlib.pyplot as plt

ZILE = 365

def exact(N):
    """1 - P(toate zilele de naștere sunt diferite)."""
    diferite = 1.0
    for i in range(N):
        diferite *= (ZILE - i) / ZILE
    return 1 - diferite

def estimare(N, grupuri):
    """Frecvența grupurilor în care două persoane au aceeași zi."""
    zile = np.sort((ZILE * np.random.random((grupuri, N))).astype(np.int16), axis=1)
    return np.mean((zile[:, 1:] == zile[:, :-1]).any(axis=1))   # după sortare, zilele egale sunt vecine

np.random.seed(1)
GRUPURI = 50_000
rezultate = {N: (exact(N), estimare(N, GRUPURI)) for N in (23, 60, 100)}
for N, (p, frecventa) in rezultate.items():
    print(f"N = {N:3}: exact {p:.7f}, simulat {frecventa:.4f}")

n = np.arange(1, 101)
plt.plot(n, [exact(k) for k in n], label="exact")
plt.plot(list(rezultate), [f for _, f in rezultate.values()], "ro", label="simulat")
plt.axhline(0.5, color="gray", linestyle="--")
plt.xlabel("numărul de persoane"); plt.ylabel("probabilitatea unei coincidențe"); plt.legend()
plt.show()
# #endregion
