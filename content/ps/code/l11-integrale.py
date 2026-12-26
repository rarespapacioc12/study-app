# #region solutie
from math import ceil
import numpy as np
from scipy.integrate import quad

EPS, ALFA, REPETARI = 0.01, 0.05, 1000

def uniforma(n):      return np.random.random(n)
def exponentiala(n):  return -np.log(1 - np.random.random(n))     # Exp(1), prin transformarea inversă

# integrala = E[f(X)]: (cum generăm X, f, margine sigură pentru Var[f(X)], valoarea exactă)
INTEGRALE = {
    "a": (uniforma, lambda u: np.sin(1 / (u + 0.01)), 1.0,
          quad(lambda x: np.sin(1 / (x + 0.01)), 0, 1, limit=500)[0]),
    "b": (uniforma, lambda u: np.pi / 2 * np.sin(np.pi / 2 * u), np.pi ** 2 / 16, 1.0),
    "c": (exponentiala, np.cos, 1.0, 0.5),
}

def n_cebasev(varianta):
    return ceil(round(varianta / (ALFA * EPS ** 2), 6))

def proportie(genereaza, f, n, exact):
    medii = np.array([f(genereaza(n)).mean() for _ in range(REPETARI)])
    return np.mean(abs(medii - exact) < EPS)

np.random.seed(1)
rezultate = {}
for nume, (genereaza, f, marginea, exact) in INTEGRALE.items():
    n1 = n_cebasev(marginea)                              # (i)
    p1 = proportie(genereaza, f, n1, exact)               # (ii)
    v = f(genereaza(1_000_000)).var()                     # (iii)
    n2 = n_cebasev(v)
    p2 = proportie(genereaza, f, n2, exact)
    rezultate[nume] = exact, n1, p1, v, n2, p2
    print(f"({nume}) exact {exact:.5f}: n = {n1}, proporția {p1:.3f};"
          f"  varianța estimată {v:.4f}: n = {n2}, proporția {p2:.3f}")
# #endregion
