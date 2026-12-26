# #region solutie
from fractions import Fraction as F
from math import comb

n, p = 10, F(1, 5)
masa = {k: comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(n + 1)}

def medie_varianta(g):
    """Media și varianța lui g(X), cu formula de transport."""
    media = sum(g(k) * q for k, q in masa.items())
    return media, sum(g(k) ** 2 * q for k, q in masa.items()) - media**2

media, varianta = medie_varianta(lambda k: k)                  # (a)
rapoarte = {k: masa[k] / masa[k - 1] for k in range(1, n + 1)}  # (b)
mod = max(masa, key=masa.get)

def punctaj(c):                                                 # (c)
    return medie_varianta(lambda k: k - c * (n - k))

print("(a) E[X] =", media, " Var[X] =", varianta)
print("(b) P(X=k)/P(X=k-1):", [str(r) for r in rapoarte.values()])
print("    cel mai probabil:", mod, "cu probabilitatea", round(float(masa[mod]), 4))
print("(d) c = 1/4: E[S], Var[S] =", *punctaj(F(1, 4)))
# #endregion
