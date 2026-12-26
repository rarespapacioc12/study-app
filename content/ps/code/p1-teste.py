# #region solutie
from fractions import Fraction as F

p1, p2 = F(9, 10), F(8, 10)          # P(D1), P(D2)

def atomi(x):
    """Probabilitățile celor patru cazuri, dacă P(D1 ∩ D2) = x."""
    return {"ambele": x, "doar primul": p1 - x, "doar al doilea": p2 - x, "niciunul": 1 - p1 - p2 + x}

# x este posibil exact când niciun atom nu are probabilitate negativă
posibile = [x for x in (F(i, 100) for i in range(101)) if min(atomi(x).values()) >= 0]

print("P(ambele) este între", float(min(posibile)), "și", float(max(posibile)))
for x in (min(posibile), p1 * p2, max(posibile)):
    print(float(x), {nume: float(q) for nume, q in atomi(x).items()})
# #endregion
