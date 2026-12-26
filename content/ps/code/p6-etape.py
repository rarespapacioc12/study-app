# #region solutie
from fractions import Fraction as F

mX, mY, sX, sY = 3, 5, 2, 1

def cov(rho): return rho * sX * sY
def var_suma(rho): return sX**2 + sY**2 + 2 * cov(rho)
def var_diferenta(rho): return sX**2 + sY**2 - 2 * cov(rho)

print("E[T] =", mX + mY, "  E[Y-X] =", mY - mX)
for rho in (F(1, 2), F(0), F(-1, 2)):
    print(f"rho = {rho}: Cov = {cov(rho)}, Var[T] = {var_suma(rho)}, Var[Y-X] = {var_diferenta(rho)}")
# #endregion
