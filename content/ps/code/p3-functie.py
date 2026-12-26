# #region solutie
from fractions import Fraction as F

def masa_functiei(g, p_X):
    """Funcția de masă a lui g(X): adunăm p_X(x) peste toți x cu g(x) = y."""
    p_Y = {}
    for x, p in p_X.items():
        p_Y[g(x)] = p_Y.get(g(x), 0) + p
    return dict(sorted(p_Y.items()))

# suma a două zaruri: și ea este o funcție, i + j, de perechea (i, j)
perechi = {(i, j): F(1, 36) for i in range(1, 7) for j in range(1, 7)}
p_X = masa_functiei(lambda w: w[0] + w[1], perechi)

abatere = masa_functiei(lambda x: abs(x - 7), p_X)     # (b)
oglindit = masa_functiei(lambda x: 14 - x, p_X)        # (c)
egale = sum(p for x, p in p_X.items() if x == 14 - x)

for y, p in abatere.items():
    print(f"P(|X-7| = {y}) = {p * 36}/36")
print("X și 14-X au aceeași distribuție:", p_X == oglindit)
print("P(X = 14-X) =", egale)
# #endregion
