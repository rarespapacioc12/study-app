# #region solutie
from fractions import Fraction as F
import random
import sympy as sp

x, mu = sp.symbols("x mu", positive=True)
diferenta = sp.factor(1 / x - (2 * mu - x) / mu**2)
print("1/x - (2μ - x)/μ² =", diferenta)

def medii(valori, ponderi):
    """(E[1/X], 1/E[X]) pentru o variabilă pozitivă, exact."""
    total = sum(ponderi)
    prob = [F(w, total) for w in ponderi]
    media = sum(v * p for v, p in zip(valori, prob))
    return sum(p / F(v) for v, p in zip(valori, prob)), 1 / media

random.seed(1)
teste = []
for _ in range(1000):
    k = random.randint(2, 6)
    valori = random.sample(range(1, 50), k)
    teste.append(medii(valori, [random.randint(1, 9) for _ in range(k)]))
print("inegalitate strictă în toate cele 1000 de cazuri:", all(a > b for a, b in teste))
print("X constant 5:", medii([5], [1]))
# #endregion
