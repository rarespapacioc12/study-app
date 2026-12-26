# #region solutie
from fractions import Fraction as F
from math import ceil, sqrt

Z95, Z99 = 1.96, 2.58          # din tabelul Z: Φ(1,96) = 0,9750 și Φ(2,58) = 0,9951

def n_tlc(varianta, eps, z):   return ceil(round(float(varianta) * z * z / eps ** 2, 6))
def n_cebasev(varianta, eps, alfa): return ceil(F(varianta) / (F(alfa) * F(eps) ** 2))

a = n_tlc(F(1, 4), 0.01, Z99), n_cebasev(F(1, 4), "0.01", "0.01")
b = n_tlc(F(4, 25), 0.01, Z99), n_cebasev(F(4, 25), "0.01", "0.01")
c = Z95 * sqrt(1 / 4) / sqrt(1000)
d = n_tlc(F(32, 9), 0.05, Z95), n_cebasev(F(32, 9), "0.05", "0.05")

print("(a) TLC, Cebâșev:", a)
print("(b) TLC, Cebâșev:", b)
print(f"(c) marja {c:.4f}; pentru jumătate: {4 * 1000} de persoane")
print("(d) TLC, Cebâșev:", d)
print("cu cuantila mai precisă 2,5758: (a)", n_tlc(F(1, 4), 0.01, 2.5758), " (b)", n_tlc(F(4, 25), 0.01, 2.5758))
# #endregion
