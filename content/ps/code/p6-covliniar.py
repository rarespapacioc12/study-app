# #region solutie
import sympy as sp

a, b, c, d = sp.symbols("a b c d", real=True)
x = sp.symbols("x1:4", real=True)      # valorile lui X
y = sp.symbols("y1:4", real=True)      # valorile lui Y
q = list(sp.symbols("q1:9"))           # probabilitățile celor 9 perechi
q.append(1 - sum(q))                   # suma lor este 1

perechi = [(xi, yj) for xi in x for yj in y]
def medie(g): return sum(g(u, v) * p for (u, v), p in zip(perechi, q))
def cov(f, g): return medie(lambda u, v: f(u, v) * g(u, v)) - medie(f) * medie(g)

X, Y = (lambda u, v: u), (lambda u, v: v)
dif_cov = sp.expand(cov(lambda u, v: a*u + b, lambda u, v: c*v + d) - a*c*cov(X, Y))
D = lambda u, v: u - v
dif_var = sp.expand(cov(D, D) - (cov(X, X) + cov(Y, Y) - 2*cov(X, Y)))
print("Cov(aX+b, cY+d) - ac·Cov(X,Y) =", dif_cov)
print("Var[X-Y] - (Var[X] + Var[Y] - 2Cov(X,Y)) =", dif_var)
# #endregion
