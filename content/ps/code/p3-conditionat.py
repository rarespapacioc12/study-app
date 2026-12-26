# #region solutie
from fractions import Fraction as F
from itertools import product

omega = list(product("CP", repeat=2))

def P(eveniment, conditie=lambda w: True):
    ramase = [w for w in omega if conditie(w)]
    return F(sum(eveniment(w) for w in ramase), len(ramase))

A = lambda w: w[0] == "C"
B = lambda w: w[1] == "C"
C = lambda w: w.count("C") == 1
A_si_B = lambda w: A(w) and B(w)

print("fără condiție:   ", P(A_si_B), "=", P(A), "·", P(B))
print("condiționat de C:", P(A_si_B, C), "față de", P(A, C), "·", P(B, C))

# (a) pe 6 rezultate egal probabile, evenimentele fiind măști de biți
def nr(X):
    return X.bit_count()

def indep_cond(X, Y, Z):
    """P(X∩Y | Z) = P(X | Z) · P(Y | Z), înmulțit cu |Z|²."""
    return nr(X & Y & Z) * nr(Z) == nr(X & Z) * nr(Y & Z)

TOT = 0b111111
verificate = 0
for Z in range(1, 64):
    for X in range(64):
        for Y in range(64):
            if indep_cond(X, Y, Z):
                assert indep_cond(X, TOT & ~Y, Z)
                verificate += 1
print("triplete (A, B, C) independente condiționat, verificate:", verificate)
# #endregion
