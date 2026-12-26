# #region solutie
import sympy as sp

x, t, c = sp.symbols("x t c", real=True)
R = sp.Rational

# (a) aria totală este 1
c0 = sp.solve(sp.Eq(sp.integrate(c * x * (1 - x), (x, 0, 1)), 1), c)[0]
p = c0 * x * (1 - x)

# (b) funcția de repartiție pe [0, 1]
F = sp.expand(sp.integrate(p.subs(x, t), (t, 0, x)))
b1 = 1 - F.subs(x, R(1, 2))
b2 = F.subs(x, R(3, 4)) - F.subs(x, R(1, 4))

# (c) media și varianța
media = sp.integrate(x * p, (x, 0, 1))
varianta = sp.integrate(x**2 * p, (x, 0, 1)) - media**2

print("c =", c0, "  F(x) =", F)
print("P(X > 1/2) =", b1, "  P(1/4 < X < 3/4) =", b2)
print("E[X] =", media, "  Var[X] =", varianta)
# #endregion
