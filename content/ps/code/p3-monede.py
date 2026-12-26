# #region solutie
from fractions import Fraction as F

# (fețele monedei, câte monede sunt de acest fel)
MONEDE = [("CC", 2), ("PP", 1), ("CP", 2)]

# un caz = (moneda, fața de sus, fața de jos), cu probabilitatea lui
cazuri = [(m, m[i], m[1 - i], F(nr, 5) * F(1, 2)) for m, nr in MONEDE for i in (0, 1)]

def cap(moneda):
    """Probabilitatea ca o aruncare a monedei să arate cap."""
    return F(moneda.count("C"), 2)

# (a) fața de jos este cap
a = sum(p for m, sus, jos, p in cazuri if jos == "C")

# (b) fața de jos este cap, știind că sus se vede cap
vazut = sum(p for m, sus, jos, p in cazuri if sus == "C")
b = sum(p for m, sus, jos, p in cazuri if sus == jos == "C") / vazut

# probabilitatea fiecărui fel de monedă după ce am văzut n capete la rând
def dupa(n):
    pondere = {m: F(nr, 5) * cap(m) ** n for m, nr in MONEDE}
    s = sum(pondere.values())
    return {m: w / s for m, w in pondere.items()}

# (c) aceeași monedă, aruncată din nou, fără să privim
c = sum(p * cap(m) for m, p in dupa(1).items())

# (d) a arătat cap și a doua oară: jos este cap doar la moneda cu două capete
d = dupa(2)["CC"]

# (e) altă monedă, aleasă din cele patru rămase
e = F(0)
for scoasa, p in dupa(2).items():
    rest = {m: nr - (m == scoasa) for m, nr in MONEDE}
    e += p * sum(F(nr, 4) * cap(m) for m, nr in rest.items())

# (f) C1 și C2: independente? dar condiționat de monedă?
p_c1 = sum(F(nr, 5) * cap(m) for m, nr in MONEDE)
p_c1c2 = sum(F(nr, 5) * cap(m) ** 2 for m, nr in MONEDE)

print("a =", a, " b =", b, " c =", c, " d =", d, " e =", e)
print("P(C1 și C2) =", p_c1c2, " P(C1)·P(C2) =", p_c1 ** 2)
# #endregion
