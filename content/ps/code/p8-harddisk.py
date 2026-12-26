# #region solutie
import sympy as sp

lam = sp.Rational(1, 2)                      # E[X] = 1/lam = 2
def coada(t): return sp.exp(-lam * t)        # P(X > t)

a = coada(2)
mt = sp.symbols("m", positive=True)
mediana = sp.solve(sp.Eq(coada(mt), sp.Rational(1, 2)), mt)[0]
c = sp.simplify(coada(5) / coada(3))
print("P(X > 2) =", a, "=", sp.N(a, 5))
print("mediana =", mediana, "=", sp.N(mediana, 5))
print("P(X > 5 | X > 3) =", c)
# #endregion
