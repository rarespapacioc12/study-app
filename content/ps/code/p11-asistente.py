# #region solutie
from fractions import Fraction as F
from math import comb, sqrt
from scipy.stats import norm

n, corecte = 1500, 910
medie, sigma = n / 2, sqrt(n / 4)
z = (corecte - medie) / sigma
z_corectat = (corecte - 0.5 - medie) / sigma
exact = F(sum(comb(n, k) for k in range(corecte, n + 1)), 2 ** n)

print(f"media {medie:.0f}, abaterea standard {sigma:.3f}, z = {z:.3f}")
print(f"TLC:      {norm.sf(z):.3g}")
print(f"corectat: {norm.sf(z_corectat):.3g}   (z = {z_corectat:.3f})")
print(f"exact:    {float(exact):.3g}")
# #endregion
