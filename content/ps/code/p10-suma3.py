# #region solutie
from fractions import Fraction as F
from math import ceil, sqrt
import numpy as np

def n_cebasev(varianta, eps, alfa):
    return ceil(F(varianta) / (F(alfa) * F(eps) ** 2))

a = n_cebasev("1/4", "0.01", "0.05")                     # p necunoscut
b = n_cebasev(F(1, 5) * F(4, 5), "0.01", "0.05")         # p <= 1/5
c_eroare = n_cebasev("1/4", "0.005", "0.1") / n_cebasev("1/4", "0.01", "0.1")
c_incredere = n_cebasev("1/4", "0.01", "0.05") / n_cebasev("1/4", "0.01", "0.1")
d = sqrt(1 / (4 * 10_000 * 0.05))                        # eps din 1/(4 n eps²) = alfa
print("(a)", a, " (b)", b)
print("(c) eroarea la jumătate: de", c_eroare, "ori; 90% -> 95%: de", c_incredere, "ori")
print(f"(d) eps = {d:.4f}")

# simularea
np.random.seed(1)
I = np.random.random((a, 3)).sum(axis=1) < 1
print(f"p ≈ {I.mean():.4f} (exact 1/6 = {1 / 6:.4f})")
# #endregion
