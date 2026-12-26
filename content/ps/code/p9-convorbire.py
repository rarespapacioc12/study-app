# #region solutie
import sympy as sp

R = sp.Rational
g1 = R(1, 2)                       # P(X > 1)

# (a) doar din P(X > s + t) = P(X > s)·P(X > t)
g2 = g1 * g1                       # P(X > 2)
g3 = g2 * g1                       # P(X > 3)
y = sp.symbols("y", nonnegative=True)
g_jum = sp.solve(sp.Eq(y * y, g1), y)[0]   # P(X > 1/2) la pătrat este P(X > 1)
print("P(X > 2) =", g2, "  P(X > 3) =", g3, "  P(X > 1/2) =", g_jum)

# (b) X ~ Exp(lam), cu exp(-lam) = 1/2
lam = -sp.log(g1)
media = 1 / lam
print("lambda =", sp.simplify(lam), "  E[X] =", sp.simplify(media), "=", sp.N(media, 5))
# #endregion
