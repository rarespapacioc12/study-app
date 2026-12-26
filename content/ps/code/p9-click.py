# #region solutie
from fractions import Fraction as F
from math import ceil
import numpy as np

def n_cebasev(varianta, eps, alfa):
    """Cel mai mic n cu varianta / (n eps²) <= alfa."""
    return ceil(F(varianta) / (F(alfa) * F(eps) ** 2))

b = n_cebasev("1/4", "0.05", "0.1")                      # p(1-p) <= 1/4
c1 = n_cebasev("1/4", "0.025", "0.1")
c2 = n_cebasev("1/4", "0.05", "0.05")
d = n_cebasev(F(1, 10) * F(9, 10), "0.05", "0.1")        # p <= 1/10
print("(b)", b, " (c)", c1, "și", c2, " (d)", d)

# cât de des este eroarea sub 5%, de fapt, cu n = 1000 de vizitatori?
np.random.seed(1)
REPETARI = 5000
for p in (0.05, 0.1, 0.3, 0.5):
    medii = np.array([(np.random.random(b) < p).mean() for _ in range(REPETARI)])
    print(f"p = {p}: media {medii.mean():.4f}, varianța {medii.var():.6f} (teoretic {p * (1 - p) / b:.6f}),"
          f" P(eroare < 0,05) ≈ {np.mean(abs(medii - p) < 0.05):.4f}")
# #endregion
