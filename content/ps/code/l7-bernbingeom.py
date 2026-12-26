# #region solutie
import numpy as np
import matplotlib.pyplot as plt
from math import comb

np.random.seed(1)
N = 100_000

def bernoulli(p, N):
    return (np.random.random(N) < p).astype(int)

def binomiala(n, p, N):
    """Suma a n variabile Bernoulli independente."""
    return (np.random.random((N, n)) < p).sum(axis=1)

def geometrica(p, N):
    """Cel mai mic k cu 1 - (1-p)^k > U."""
    if p == 1: return np.ones(N, dtype=int)
    u = np.random.random(N)
    return np.maximum(1, np.ceil(np.log(1 - u) / np.log(1 - p))).astype(int)

def masa_bernoulli(k, p): return p if k == 1 else 1 - p
def masa_binomiala(k, n, p): return comb(n, k) * p**k * (1 - p) ** (n - k)
def masa_geometrica(k, p): return (1 - p) ** (k - 1) * p

def frecvente(date, valori):
    return np.array([(date == k).mean() for k in valori])

cazuri = [
    ("Bernoulli(0.3)", bernoulli(0.3, N), range(2), lambda k: masa_bernoulli(k, 0.3)),
    ("Bin(10, 0.4)", binomiala(10, 0.4, N), range(11), lambda k: masa_binomiala(k, 10, 0.4)),
    ("Geom(0.2)", geometrica(0.2, N), range(1, 26), lambda k: masa_geometrica(k, 0.2)),
]
fig, axe = plt.subplots(1, 3, figsize=(14, 4))
abateri = {}
for ax, (nume, date, valori, masa) in zip(axe, cazuri):
    f, teorie = frecvente(date, valori), np.array([masa(k) for k in valori])
    abateri[nume] = abs(f - teorie).max()
    print(nume, " media simulată", round(date.mean(), 3), " abaterea maximă", round(abateri[nume], 4))
    ax.bar(valori, f, alpha=0.5, label="frecvență")
    ax.plot(valori, teorie, "ro", label="funcția de masă")
    ax.set_title(nume); ax.legend()
plt.show()
# #endregion
