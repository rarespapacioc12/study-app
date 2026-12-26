# #region solutie
import numpy as np
import matplotlib.pyplot as plt
from math import comb

np.random.seed(1)
N = 100_000

def masa_poisson(lam, eps=1e-12):
    """p(0), p(1), ... până când restul sumei este sub eps; p(k) = p(k-1)·lam/k."""
    p = [np.exp(-lam)]
    while 1 - sum(p) > eps:
        p.append(p[-1] * lam / len(p))
    return np.array(p)

def simuleaza_poisson(lam, N):
    """Strategia de la EX#2: cel mai mic k cu p(0) + ... + p(k) > U."""
    sume = np.cumsum(masa_poisson(lam))
    return np.searchsorted(sume, np.random.random(N), side="right")

def masa_binomiala(n, p):
    return np.array([comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(n + 1)])

# i) histograma și funcția de masă
lam = 2
x, p = simuleaza_poisson(lam, N), masa_poisson(lam)
k = np.arange(9)
frecvente = np.array([(x == j).mean() for j in k])
print("media și varianța simulate:", x.mean(), x.var())
fig, (st, dr) = plt.subplots(1, 2, figsize=(12, 4))
st.bar(k, frecvente, alpha=0.5, label="frecvență")
st.plot(k, p[:9], "ro", label="Poisson(2)")
st.legend()

# ii) Bin(n, 2/n) se apropie de Poisson(2)
distante = {}
for n in (5, 15, 50):
    b = np.zeros(max(n + 1, len(p))); b[:n + 1] = masa_binomiala(n, lam / n)
    q = np.zeros(len(b)); q[:len(p)] = p
    distante[n] = abs(b - q).max()
    print(f"n = {n}: cea mai mare diferență între mase {distante[n]:.4f}")
    dr.plot(k, b[:9], "o-", label=f"Bin({n}, 2/{n})")
dr.plot(k, p[:9], "k--", label="Poisson(2)")
dr.legend()
plt.show()
# #endregion
