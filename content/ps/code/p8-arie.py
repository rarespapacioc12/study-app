# #region solutie
import sympy as sp

x = sp.symbols("x", real=True)
def medie(g): return sp.integrate(g, (x, 0, 1))   # densitatea este 1 pe [0, 1]

aria_medie = medie(x**2)
latura_medie = medie(x)
diferenta = aria_medie - latura_medie**2
print("E[X^2] =", aria_medie, "  E[X]^2 =", latura_medie**2)
print("diferența =", diferenta, "= Var[X] =", medie((x - latura_medie) ** 2))
# #endregion
