# #region solutie
from fractions import Fraction as F
from itertools import combinations

# un spațiu mic, cu probabilități inegale
p = {1: F(1, 2), 2: F(1, 4), 3: F(1, 6), 4: F(1, 12)}
evenimente = [frozenset(c) for r in range(5) for c in combinations(p, r)]

def P(A):
    return sum((p[w] for w in A), F(0))

# diferența dintre cele două părți ale inegalității, pentru toate perechile
diferente = {(A, B): P(A & B) - (P(A) + P(B) - 1) for A in evenimente for B in evenimente}

print("cea mai mică diferență:", min(diferente.values()))
print("egalitate exact când A ∪ B = Ω:",
      all((d == 0) == (A | B == set(p)) for (A, B), d in diferente.items()))
# #endregion
