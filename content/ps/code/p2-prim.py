# #region solutie
from itertools import combinations

def perechi_independente(n):
    """Perechile (A, B) independente pe {1, ..., n}, ambele diferite de mulțimea vidă și de Ω."""
    omega = range(1, n + 1)
    proprii = [frozenset(c) for r in range(1, n) for c in combinations(omega, r)]
    # |A ∩ B| / n = |A| / n · |B| / n
    return [(A, B) for A in proprii for B in proprii if n * len(A & B) == len(A) * len(B)]

gasite = {n: perechi_independente(n) for n in range(2, 8)}
for n, perechi in gasite.items():
    exemplu = [sorted(X) for X in perechi[0]] if perechi else "niciuna"
    print(f"n = {n}: {len(perechi)} perechi; exemplu: {exemplu}")
# #endregion
