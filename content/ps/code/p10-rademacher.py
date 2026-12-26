# #region solutie
from fractions import Fraction as F
from itertools import product
from math import comb, sqrt
import numpy as np

def P_S(n, k):
    """P(S_n = k) din formula cu binomiala."""
    return F(comb(n, (n + k) // 2), 2 ** n) if abs(k) <= n and (n + k) % 2 == 0 else F(0)

# (a) formula, față de toate cele 2^n drumuri
for n in range(1, 11):
    pozitii = [sum(w) for w in product((-1, 1), repeat=n)]
    assert all(P_S(n, k) == F(pozitii.count(k), 2 ** n) for k in range(-n - 1, n + 2))
print("(a) P(S_2n = 0):", [str(P_S(2 * n, 0)) for n in (1, 2, 3)])

# (b) și (c)
for n in (1, 4, 25, 100):
    rep = {k: P_S(n, k) for k in range(-n, n + 1)}
    m1 = sum(abs(k) * p for k, p in rep.items())
    m2 = sum(k * k * p for k, p in rep.items())
    coada = sum(p for k, p in rep.items() if k * k >= 4 * n)      # c = 2
    print(f"n = {n}: E[S²] = {m2}, E|S| = {float(m1):.4f} <= {sqrt(n):.4f}, P(|S| >= 2√n) = {float(coada):.4f} <= 0.25")

# (d) marginea n^(1-2a) / eps², pentru a = 0,75 și eps = 0,1
for n in (10 ** 4, 10 ** 6, 10 ** 8):
    print(f"(d) n = {n}: {n ** (1 - 1.5) / 0.1 ** 2:.4f}")

# (e) pasul la dreapta are probabilitatea p
np.random.seed(1)
p, n, N = 0.7, 1000, 10_000
S = 2 * (np.random.random((N, n)) < p).sum(axis=1) - n
print(f"(e) media {S.mean():.1f} (teoretic {n * (2 * p - 1):.0f}), varianța {S.var():.0f} (teoretic {4 * n * p * (1 - p):.0f}),"
      f" S_n/n ≈ {S.mean() / n:.3f}")
# #endregion
