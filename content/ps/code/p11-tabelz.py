# #region solutie
from scipy.stats import norm

def Phi(z):    return round(norm.cdf(z), 4)      # valoarea din tabelul Z
def PhiInv(p): return norm.ppf(p)

a = b = Phi(1.25)                                # (a), (b): variabilă continuă
c = 1 - Phi(1.25)
d = 2 * Phi(1.25) - 1
e = Phi(1.35) - (1 - Phi(0.77))
f = PhiInv(0.8)
g = PhiInv((1 + 0.95) / 2)

print(f"(a) = (b) = {a:.4f}  (c) {c:.4f}  (d) {d:.4f}  (e) {e:.4f}")
print(f"(f) z = {f:.4f}   în tabel: Φ(0,84) = {Phi(0.84):.4f}, Φ(0,85) = {Phi(0.85):.4f}")
print(f"(g) z = {g:.4f}   în tabel: Φ(1,96) = {Phi(1.96):.4f}")
# #endregion
