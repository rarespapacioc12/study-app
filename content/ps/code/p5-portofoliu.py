# #region solutie
from fractions import Fraction as F
from itertools import product

def momente(a, b):
    """Media și varianța câștigului pentru a acțiuni Matematica și b Informatica."""
    castiguri = [a * x + b * y for x, y in product((-1, 1), repeat=2)]   # 4 cazuri egal probabile
    media = F(sum(castiguri), 4)
    return media, F(sum(c * c for c in castiguri), 4) - media**2

for a, b in ((100, 0), (50, 10), (40, 12)):
    print(f"({a}, {b}): media {momente(a, b)[0]}, varianța {momente(a, b)[1]}")

# (b) toate portofoliile de exact 1000 de lei cu acțiuni întregi: 10a + 50b = 1000
portofolii = [(100 - 5 * b, b) for b in range(21)]
optim = min(portofolii, key=lambda ab: momente(*ab)[1])
print("optim, acțiuni întregi:", optim, "varianța", momente(*optim)[1])

# cu fracțiuni de acțiuni: minimul lui (100-5b)^2 + b^2
b = F(500, 26)
print("optim, cu fracțiuni:", 100 - 5 * b, b, "varianța", momente(100 - 5 * b, b)[1])
# #endregion
