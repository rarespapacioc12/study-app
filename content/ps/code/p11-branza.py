# #region solutie
from fractions import Fraction as F
from math import sqrt
import numpy as np
from scipy.stats import norm

aduce = {F(1): F(1, 10), F(1, 2): F(2, 10), F(1, 4): F(4, 10), F(0): F(3, 10)}
medie = sum(x * p for x, p in aduce.items())
varianta = sum(x * x * p for x, p in aduce.items()) - medie ** 2
sigma = sqrt(varianta)
print("media", medie, " varianța", varianta, f" sigma {sigma:.4f}")

def tlc(n):
    """P(S_n >= n/4), aproximată cu TLC."""
    return norm.cdf(sqrt(n) * float(medie - F(1, 4)) / sigma)

def exact(n):
    """Aceeași probabilitate, exact: adunăm repartiția în sferturi de kg."""
    sfert = np.array([0.3, 0.4, 0.2, 0.0, 0.1])      # 0, 1, 2, 3, 4 sferturi
    rep = np.array([1.0])
    for _ in range(n):
        rep = np.convolve(rep, sfert)
    return rep[n:].sum()

print(f"(a) n = 100: TLC {tlc(100):.4f}, exact {exact(100):.4f}")
n_tlc = next(n for n in range(1, 1000) if tlc(n) >= 0.9)
n_exact = next(n for n in range(1, 1000) if all(exact(k) >= 0.9 for k in range(n, n + 30)))
print(f"(b) TLC: n = {n_tlc} ({tlc(n_tlc):.4f}); exact: n = {n_exact} ({exact(n_exact):.4f})")
# #endregion
