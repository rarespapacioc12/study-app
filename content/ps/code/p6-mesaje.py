# #region solutie
import sympy as sp

lam, n = sp.symbols("lambda n", positive=True)

def masa(l, k): return sp.exp(-l) * l**k / sp.factorial(k)

# (a) P(X = 1) = P(X = 2)
solutii = sp.solve(sp.Eq(lam, lam**2 / 2), lam)
l0 = solutii[0]
media, varianta, moment2 = l0, l0, l0 + l0**2
print("lambda =", solutii, " E =", media, " Var =", varianta, " E[X^2] =", moment2)

# (b) raportul termenilor vecini și valorile cele mai probabile
raport = sp.gammasimp(masa(lam, n) / masa(lam, n - 1))
def moduri(l, pana_la=30):
    p = [masa(l, k) for k in range(pana_la)]
    maxim = max(p, key=float)
    return [k for k in range(pana_la) if sp.simplify(p[k] - maxim) == 0]
print("raport =", raport)
print("moduri: lambda = 2 ->", moduri(sp.Integer(2)), " lambda = 7/2 ->", moduri(sp.Rational(7, 2)))
# #endregion
