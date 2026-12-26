# #region solutie
from fractions import Fraction as F
from itertools import combinations

# un spațiu cu rezultate de probabilitate 0
p = {1: F(1, 3), 2: F(2, 3), 3: F(0), 4: F(0)}
evenimente = [frozenset(c) for r in range(5) for c in combinations(p, r)]

def P(A):
    return sum((p[w] for w in A), F(0))

def independente(A, B):
    return P(A & B) == P(A) * P(B)

extreme = [E for E in evenimente if P(E) in (0, 1)]
universale = [E for E in evenimente if all(independente(A, E) for A in evenimente)]

print("evenimente cu probabilitatea 0 sau 1:", [sorted(E) for E in extreme])
print("independente de toate evenimentele:  ", [sorted(E) for E in universale])
# #endregion
