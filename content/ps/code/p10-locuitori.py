# #region solutie
from fractions import Fraction as F
from itertools import permutations
from math import ceil

# un oraș mic: N locuitori, primii K susțin proiectul; toate alegerile ordonate a n locuitori diferiți
N, K, n = 6, 2, 3
q = F(K, N)
alegeri = [tuple(int(i < K) for i in w) for w in permutations(range(N), n)]
def E(g): return F(sum(g(x) for x in alegeri)) / len(alegeri)

print("(a) P(X_i = 1):", [str(E(lambda x: x[i])) for i in range(n)], " q =", q)
cov = E(lambda x: x[0] * x[1]) - E(lambda x: x[0]) * E(lambda x: x[1])
print("(b) Cov(X1, X2) =", cov, " formula:", -q * (1 - q) / (N - 1))
var = E(lambda x: F(sum(x), n) ** 2) - E(lambda x: F(sum(x), n)) ** 2
print("(c) Var =", var, " formula:", q * (1 - q) / n * F(N - n, N - 1))

# (d), (e): câți locuitori ajung, cu Cebâșev
eps, alfa = F(2, 100), F(5, 100)
n0 = F(1, 4) / (alfa * eps ** 2)
def n_finit(N): return ceil(n0 * N / (N - 1 + n0))
print("(d)", n0)
for oras in (50_000, 2_100_000, 10 ** 9):
    print("(e) N =", oras, "->", n_finit(oras))
# #endregion
