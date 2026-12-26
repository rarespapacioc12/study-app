# #region solutie
from fractions import Fraction as F

SENSIBILITATE, SPECIFICITATE = F(98, 100), F(99, 100)

def dupa_pozitiv(prior):
    """P(B | +), pornind de la șansa inițială P(B) = prior."""
    adevarat = SENSIBILITATE * prior
    fals = (1 - SPECIFICITATE) * (1 - prior)
    return adevarat / (adevarat + fals)

tabel = {}
for prior in (F(1, 1000), F(1, 100), F(1, 10), F(1, 2)):
    un_test = dupa_pozitiv(prior)
    doua_teste = dupa_pozitiv(un_test)          # al doilea test pornește de la șansa actualizată
    tabel[prior] = (un_test, doua_teste)
    print(f"P(B) = {float(prior):<6} P(B | +) = {un_test} = {float(un_test):.4f}   P(B | ++) = {float(doua_teste):.4f}")
# #endregion
