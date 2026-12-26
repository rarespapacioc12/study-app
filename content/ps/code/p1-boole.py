# #region solutie
from fractions import Fraction as F
from itertools import combinations, product

p = {1: F(1, 2), 2: F(1, 3), 3: F(1, 6), 4: F(0)}
evenimente = [frozenset(c) for r in range(5) for c in combinations(p, r)]

def P(A):
    return sum((p[w] for w in A), F(0))

def disjuncte(sir):
    """B_n = A_n fără elementele care au apărut deja în A_1, ..., A_(n-1)."""
    vazute, B = frozenset(), []
    for A in sir:
        B.append(A - vazute)
        vazute |= A
    return B

verificate = 0
for sir in product(evenimente, repeat=3):
    B = disjuncte(sir)
    reuniune = frozenset().union(*sir)
    assert frozenset().union(*B) == reuniune                         # aceeași reuniune
    assert all(not (X & Y) for X, Y in combinations(B, 2))           # disjuncte două câte două
    assert P(reuniune) == sum(P(X) for X in B) <= sum(P(A) for A in sir)
    verificate += 1

print("șiruri verificate:", verificate)
# #endregion
