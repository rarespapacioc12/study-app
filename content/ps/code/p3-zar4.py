# #region solutie
from fractions import Fraction as F

fete = (1, 2, 3, 4)
p_cond = {}
for prima in fete:
    if prima <= 2:                                              # mai aruncăm o dată
        p_cond[prima] = F(sum(prima + a_doua >= 4 for a_doua in fete), 4)
    else:                                                       # ne oprim
        p_cond[prima] = F(int(prima >= 4))

p = sum(F(1, 4) * q for q in p_cond.values())
for prima, q in p_cond.items():
    print(f"P(suma ≥ 4 | prima = {prima}) =", q)
print("P(suma ≥ 4) =", p)
# #endregion
