# #region solutie
from itertools import combinations, product

OMEGA = frozenset(range(4))
parti = [frozenset(c) for r in range(5) for c in combinations(OMEGA, r)]   # cele 16 submulțimi

def compl(A):
    return OMEGA - A

def reuniune(familie):
    return frozenset(w for w in OMEGA if any(w in A for A in familie))

def intersectie(familie):
    return frozenset(w for w in OMEGA if all(w in A for A in familie))

verificate = 0
for familie in product(parti, repeat=3):
    complemente = [compl(A) for A in familie]
    assert compl(reuniune(familie)) == intersectie(complemente)
    assert compl(intersectie(familie)) == reuniune(complemente)
    verificate += 1

print("familii verificate:", verificate)
# #endregion
