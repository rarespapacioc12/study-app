# #region solutie
import sympy as sp

z = sp.symbols("z", real=True)
phi = sp.exp(-z ** 2 / 2) / sp.sqrt(2 * sp.pi)
def E(g): return sp.integrate(sp.expand(g) * phi, (z, -sp.oo, sp.oo))

# (a) P(|X - mu| < k sigma) față de marginea lui Cebâșev
for k in (1, 2, 3):
    p = sp.integrate(phi, (z, -k, k))
    print(f"(a) k = {k}: {float(p):.4f}, Cebâșev: cel puțin {1 - sp.Rational(1, k ** 2)}")

# (c) E[Z g(Z)] = E[g'(Z)]: ajunge pentru fiecare putere z^k, fiindcă ambele părți sunt liniare în g
print("(c) egalitatea, pentru z^0, ..., z^8:", all(E(z * z ** k) == E(sp.diff(z ** k, z)) for k in range(9)))
momente = [E(z ** (2 * k)) for k in range(1, 6)]
print("    E[Z^2k], k = 1..5:", momente, " Var[Z²] =", momente[1] - momente[0] ** 2)

# (d) 1 - Phi(x) față de phi(x)/x
def coada(a):   return float(sp.erfc(a / sp.sqrt(2)).evalf(20) / 2)
def margine(a): return float(phi.subs(z, a).evalf(20) / a)
for a in (1, 2, 3, 6):
    print(f"(d) x = {a}: P(Z > x) = {coada(a):.4g} <= {margine(a):.4g}")
# #endregion
