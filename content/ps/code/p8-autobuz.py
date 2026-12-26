# #region solutie
from fractions import Fraction as F
import numpy as np

# T = minutul sosirii, uniform pe [0, 30]; autobuzele pleacă la minutele 0, 15, 30
def prob(intervale): return sum(F(b - a, 30) for a, b in intervale)

sub_5 = prob([(10, 15), (25, 30)])
peste_10 = prob([(0, 5), (15, 20)])
print("P(așteaptă < 5) =", sub_5, "  P(așteaptă > 10) =", peste_10)

np.random.seed(1)
t = 30 * np.random.random(1_000_000)
asteptare = np.where(t <= 15, 15 - t, 30 - t)
sim_5, sim_10 = (asteptare < 5).mean(), (asteptare > 10).mean()
print("simulat:", sim_5, sim_10)
# #endregion
