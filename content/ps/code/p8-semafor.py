# #region solutie
from fractions import Fraction as F
import numpy as np
import matplotlib.pyplot as plt

def repartitie(x):
    """P(X <= x): verde (așteptare 0) sau roșu (uniform pe [0, 60])."""
    if x < 0: return F(0)
    uniforma = min(F(x) / 60, F(1))
    return F(1, 2) * 1 + F(1, 2) * uniforma

salt_in_0 = repartitie(0) - 0          # P(X = 0) = F(0) - F(0-)
peste_30 = 1 - repartitie(30)
print("P(X = 0) =", salt_in_0, "  P(X > 30) =", peste_30)

np.random.seed(1)
N = 1_000_000
verde = np.random.random(N) < 0.5
asteptare = np.where(verde, 0, 60 * np.random.random(N))
sim_0, sim_30 = (asteptare == 0).mean(), (asteptare > 30).mean()
print("simulat:", sim_0, sim_30)

plt.plot([-20, 0], [0, 0], "b", [0, 60, 80], [0.5, 1, 1], "b")
plt.plot(0, 0.5, "bo"); plt.plot(0, 0, "bo", mfc="white")
plt.title("F are un salt de 1/2 în 0")
plt.show()
# #endregion
