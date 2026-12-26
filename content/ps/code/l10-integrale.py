# #region solutie
from math import ceil
import numpy as np
from scipy.integrate import quad

EPS, ALFA, REPETARI = 0.01, 0.05, 1000

# integrala = E[f(U)], cu U uniformă pe (0, 1); a doua valoare este o margine sigură pentru Var[f(U)]
INTEGRALE = {
    "a": (lambda u: u ** 2, 1 / 4),                                       # f între 0 și 1
    "b": (lambda u: np.sin(1 / (u + 0.01)), 1.0),                         # f între -1 și 1
    "c": (lambda u: np.pi / 2 * np.sin(np.pi / 2 * u), np.pi ** 2 / 16),  # f între 0 și pi/2
}

def n_cebasev(varianta):
    return ceil(round(varianta / (ALFA * EPS ** 2), 6))

def proportie(f, n, exact):
    """Proporția repetărilor cu eroarea sub EPS."""
    medii = np.array([f(np.random.random(n)).mean() for _ in range(REPETARI)])
    return np.mean(abs(medii - exact) < EPS)

np.random.seed(1)
rezultate = {}
for nume, (f, marginea) in INTEGRALE.items():
    exact = quad(f, 0, 1, limit=500)[0]
    n1 = n_cebasev(marginea)                          # (i)
    p1 = proportie(f, n1, exact)                      # (ii)
    v = f(np.random.random(1_000_000)).var()          # (iii)
    n2 = n_cebasev(v)
    p2 = proportie(f, n2, exact)
    rezultate[nume] = exact, n1, p1, v, n2, p2
    print(f"({nume}) exact {exact:.5f}: n = {n1}, proporția {p1:.3f};"
          f"  varianța estimată {v:.4f}: n = {n2}, proporția {p2:.3f}")
# #endregion
