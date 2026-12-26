# #region solutie
import sympy as sp

# o variabilă cu trei valori oarecare x1, x2, x3 și probabilități p1, p2, 1-p1-p2
x = sp.symbols("x1:4", real=True)
p1, p2 = sp.symbols("p1 p2", positive=True)
a, mu, sigma = sp.symbols("a mu sigma", real=True)
prob = (p1, p2, 1 - p1 - p2)

def E(g):
    return sum(g(v) * p for v, p in zip(x, prob))

media = E(lambda v: v)
varianta = E(lambda v: (v - media) ** 2)

# (b) E[(X-a)^2] = Var[X] + (μ-a)^2
b = sp.expand(E(lambda v: (v - a) ** 2) - varianta - (media - a) ** 2)
# (c) media și varianța lui Z = (X-μ)/σ
s = sp.sqrt(varianta)
media_Z = sp.simplify(E(lambda v: (v - media) / s))
varianta_Z = sp.simplify(E(lambda v: ((v - media) / s) ** 2) - media_Z**2)
print("(b) diferența:", b)
print("(c) E[Z] =", media_Z, "  Var[Z] =", varianta_Z)
# #endregion
