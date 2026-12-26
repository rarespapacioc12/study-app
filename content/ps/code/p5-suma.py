# #region solutie
from fractions import Fraction as F
from itertools import product

def momente(omega, X):
    """Media și varianța lui X pe un spațiu finit cu rezultate egal probabile."""
    media = F(sum(X(w) for w in omega), len(omega))
    return media, F(sum(X(w) ** 2 for w in omega), len(omega)) - media**2

# (a) independente două câte două, dar nu și împreună: doi biți și „sau exclusiv”
omega = list(product((0, 1), repeat=2))
X = [lambda w: w[0], lambda w: w[1], lambda w: w[0] ^ w[1]]
suma_variantelor = sum(momente(omega, Xi)[1] for Xi in X)
varianta_sumei = momente(omega, lambda w: sum(Xi(w) for Xi in X))[1]
print("(a) Var[X1+X2+X3] =", varianta_sumei, "  suma varianțelor =", suma_variantelor)

# (b) suma a n zaruri, prin enumerare
zaruri = {}
for n in range(1, 6):
    aruncari = list(product(range(1, 7), repeat=n))
    zaruri[n] = momente(aruncari, sum) + momente(aruncari, lambda w: F(sum(w), n))
    print(f"(b) n={n}: E[S]={zaruri[n][0]}, Var[S]={zaruri[n][1]}, "
          f"E[S/n]={zaruri[n][2]}, Var[S/n]={zaruri[n][3]}")
# #endregion
