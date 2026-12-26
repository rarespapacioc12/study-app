# #region solutie
from fractions import Fraction as F
from itertools import permutations
from math import sqrt

# bilele sunt distincte: două roșii (1) și două albe (0); perechile ordonate sunt egal probabile
bile = [1, 1, 0, 0]
extrageri = [(bile[i], bile[j]) for i, j in permutations(range(4), 2)]
masa = {pt: F(extrageri.count(pt), len(extrageri)) for pt in sorted(set(extrageri))}

def medie(g): return sum(g(x, y) * p for (x, y), p in masa.items())

p_x1, p_y1 = medie(lambda x, y: x), medie(lambda x, y: y)
independente = masa[1, 1] == p_x1 * p_y1
cov = medie(lambda x, y: x * y) - p_x1 * p_y1
varX, varY = p_x1 * (1 - p_x1), p_y1 * (1 - p_y1)
rho = cov / sqrt(varX * varY)
var1 = varX + varY + 2 * cov
var2 = medie(lambda x, y: (x + y) ** 2) - medie(lambda x, y: x + y) ** 2

print("(X, Y):", {k: str(v) for k, v in masa.items()}, " independente:", independente)
print("Cov =", cov, " rho =", rho, " Var[N] =", var1, "=", var2)
# #endregion
