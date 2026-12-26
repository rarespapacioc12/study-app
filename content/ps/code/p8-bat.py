# #region solutie
import sympy as sp
import numpy as np

x = sp.symbols("x", real=True)
R = sp.Rational

# (a) L > 2/3 înseamnă x < 1/3 sau x > 2/3
a = R(1, 3) + (1 - R(2, 3))

# (b) formula de transport, cu f(x) = max(x, 1 - x) și densitatea 1 pe [0, 1]
media = sp.integrate(1 - x, (x, 0, R(1, 2))) + sp.integrate(x, (x, R(1, 2), 1))
print("P(L > 2/3) =", a, "  E[L] =", media)

np.random.seed(1)
u = np.random.random(1_000_000)
L = np.maximum(u, 1 - u)
sim_a, sim_media = (L > 2 / 3).mean(), L.mean()
print("simulat:", sim_a, sim_media)
# #endregion
