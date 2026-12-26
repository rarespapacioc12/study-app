# #region solutie
from itertools import combinations

def reuniuni(atomi):
    """σ-algebra formată din toate reuniunile unor atomi disjuncți."""
    return {frozenset().union(*alesi) for r in range(len(atomi) + 1) for alesi in combinations(atomi, r)}

def este_sigma_algebra(familie, total):
    """Pe o mulțime finită ajung reuniunile de câte două mulțimi."""
    return (len(familie) > 0
            and all(A <= total for A in familie)
            and all(total - A in familie for A in familie)
            and all(A | B in familie for A in familie for B in familie))

OMEGA = frozenset(range(1, 7))
F = reuniuni([frozenset({1}), frozenset({2, 3}), frozenset({4}), frozenset({5, 6})])

rezultate = []
for B in F:
    G = {A & B for A in F}
    rezultate.append(este_sigma_algebra(G, B))

print("F are", len(F), "elemente; G este σ-algebră pe B pentru toți B din F:", all(rezultate))
# #endregion
