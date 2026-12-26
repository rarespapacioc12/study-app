# #region solutie
from fractions import Fraction as F
from math import sqrt
import matplotlib.pyplot as plt

puncte = [(0, 0), (0, 1), (1, 0), (1, 2), (2, 1), (2, 2)]
masa = {pt: F(1, 6) for pt in puncte}

def medie(g): return sum(g(x, y) * p for (x, y), p in masa.items())
def repartitie(g):
    r = {}
    for (x, y), p in masa.items(): r[g(x, y)] = r.get(g(x, y), 0) + p
    return r

# (a) marginalele și independența
pX, pY = repartitie(lambda x, y: x), repartitie(lambda x, y: y)
independente = all(masa.get((x, y), 0) == pX[x] * pY[y] for x in pX for y in pY)

# (b) covarianța: media ariilor cu semn
mx, my = medie(lambda x, y: x), medie(lambda x, y: y)
arii = {(x, y): (x - mx) * (y - my) for x, y in puncte}
cov = sum(arii[pt] * masa[pt] for pt in puncte)
varX, varY = medie(lambda x, y: (x - mx) ** 2), medie(lambda x, y: (y - my) ** 2)
rho = cov / sqrt(varX * varY)

# (c) varianța sumei, în două moduri
var1 = varX + varY + 2 * cov
pS = repartitie(lambda x, y: x + y)
mS = sum(s * p for s, p in pS.items())
var2 = sum((s - mS) ** 2 * p for s, p in pS.items())

print("X:", {k: str(v) for k, v in pX.items()}, "\nY:", {k: str(v) for k, v in pY.items()}, "\nindependente:", independente)
print("arii:", {k: str(v) for k, v in arii.items()}, " Cov =", cov, " rho =", rho)
print("Var[X+Y] =", var1, "=", var2)

for (x, y), a in arii.items():
    culoare = "blue" if a > 0 else "red"
    plt.gca().add_patch(plt.Rectangle((mx, my), x - mx, y - my, fill=False, ec=culoare))
    plt.plot(x, y, "ko")
plt.axhline(my, ls="--"); plt.axvline(mx, ls="--")
plt.show()
# #endregion
