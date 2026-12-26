# #region solutie
import sympy as sp

x = sp.symbols("x", positive=True)
R = sp.Rational
F = x**2                      # pe [0, 1]

p = sp.diff(F, x)             # (a)
b1 = F.subs(x, R(1, 2))       # (b)
b2 = F.subs(x, R(3, 4)) - F.subs(x, R(1, 4))

def medie(g): return sp.integrate(sp.simplify(g * p), (x, 0, 1))
media = medie(x)              # (c)
varianta = medie(x**2) - media**2
invers = medie(1 / x)

print("p(x) =", p, "pe [0, 1]")
print("P(X <= 1/2) =", b1, "  P(X = 1/2) = 0   P(1/4 < X <= 3/4) =", b2)
print("E[X] =", media, "  Var[X] =", varianta, "  E[1/X] =", invers)
# #endregion
