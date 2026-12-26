# #region solutie
from fractions import Fraction as F
from math import ceil
import numpy as np

def n_cebasev(varianta, eps, alfa):
    return ceil(F(varianta) / (F(alfa) * F(eps) ** 2))

exact = F(16, 3)
E_Y2 = 16 * 4 * F(1, 2)             # E[Y²] = 16 E[4U] = 64 E[U]
varianta = E_Y2 - exact ** 2        # 32/9
marginit = F(8 ** 2, 4)             # Y ia valori în [0, 8]: Var[Y] <= 8²/4

n1 = n_cebasev(marginit, "0.05", "0.05")
n2 = n_cebasev(varianta, "0.05", "0.05")
print("varianța exactă:", varianta, " marginea:", marginit)
print("simulări suficiente:", n1, "(doar cu 0 <= Y <= 8),", n2, "(cu varianța exactă)")

def estimator(n):
    U = np.random.random(n)
    return np.mean(4 * np.sqrt(4 * U))

np.random.seed(1)
erori = np.array([abs(estimator(n2) - float(exact)) for _ in range(500)])
print(f"o estimare: {estimator(n2):.4f}; exact {float(exact):.4f}")
print("proporția erorilor sub 0,05, în 500 de repetări:", np.mean(erori < 0.05))
# #endregion
