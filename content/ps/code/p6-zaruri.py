# #region solutie
from fractions import Fraction as F
from itertools import product
from math import sqrt

aruncari = list(product(range(1, 7), repeat=2))
def medie(g): return F(sum(g(x, y) for x, y in aruncari), 36)
def prob(ev): return F(sum(ev(x, y) for x, y in aruncari), 36)
def cov(f, g): return medie(lambda x, y: f(x, y) * g(x, y)) - medie(f) * medie(g)

X = lambda x, y: x
S = lambda x, y: x + y
D = lambda x, y: x - y

# (a)
rho2 = cov(X, S) ** 2 / (cov(X, X) * cov(S, S))   # pătratul lui rho, exact
rho = float(cov(X, S)) / sqrt(cov(X, X) * cov(S, S))
print("Cov(X,S) =", cov(X, S), " Var[S] =", cov(S, S), " rho^2 =", rho2, " rho =", rho)

# (b)
cov_SD = cov(S, D)
impreuna = prob(lambda x, y: x + y == 2 and x - y == 1)
produs = prob(lambda x, y: x + y == 2) * prob(lambda x, y: x - y == 1)
print("Cov(S,D) =", cov_SD, "  P(S=2, D=1) =", impreuna, "  P(S=2)P(D=1) =", produs)
# #endregion
