# #region solutie
from fractions import Fraction as F
from itertools import combinations

p = {1: F(1, 2), 2: F(1, 4), 3: F(1, 6), 4: F(1, 12)}
evenimente = [frozenset(c) for r in range(1, 5) for c in combinations(p, r)]   # toate au probabilitate > 0

def P(A):
    return sum((p[w] for w in A), F(0))

def Pcond(A, B):
    return P(A & B) / P(B)

creste = 0
for A in evenimente:
    for B in evenimente:
        prima, a_doua = Pcond(A, B) > P(A), Pcond(B, A) > P(B)
        assert prima == a_doua == (P(A & B) > P(A) * P(B))
        creste += prima

print("perechi verificate:", len(evenimente) ** 2, "; în", creste, "dintre ele B crește șansa lui A")
# #endregion
