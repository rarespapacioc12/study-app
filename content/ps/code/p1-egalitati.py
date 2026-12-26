# #region solutie
from itertools import product

# a, b, c spun dacă un element x este în A, în B, respectiv în C.
# O egalitate de mulțimi este adevărată mereu dacă cele două părți coincid în toate cele 8 cazuri.
egalitati = {
    "a": (lambda a, b, c: a or (b and c),    lambda a, b, c: (a or b) and (a or c)),
    "b": (lambda a, b, c: a and (b and c),   lambda a, b, c: (a and b) and c),
    "c": (lambda a, b, c: (a or b) and c,    lambda a, b, c: a or (b and c)),
    "d": (lambda a, b, c: a and not (b and c), lambda a, b, c: (a and not b) or (a and not c)),
}

diferente = {}
for nume, (stanga, dreapta) in egalitati.items():
    diferente[nume] = [caz for caz in product((True, False), repeat=3) if stanga(*caz) != dreapta(*caz)]
    print(nume, "adevărată mereu" if not diferente[nume] else f"diferă pentru (în A, în B, în C) = {diferente[nume]}")
# #endregion
