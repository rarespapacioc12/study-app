# #region solutie
from fractions import Fraction as F
import sympy as sp

# a = P(primul zar = 1), b = P(primul zar = 6). Dacă sumele 2 și 12 au
# probabilitatea 1/11, al doilea zar este obligat: q1 = 1/(11a), q6 = 1/(11b).
def suma_7_cel_putin(a, b):
    q1, q6 = F(1, 11) / a, F(1, 11) / b
    return a * q6 + b * q1          # doar cazurile (1,6) și (6,1)

valori = [F(i, 60) for i in range(1, 60)]
minim = min(suma_7_cel_putin(a, b) for a in valori for b in valori)
print("P(suma = 7) este cel puțin", minim, "dar trebuie să fie", F(1, 11))

# a doua demonstrație, cu polinoame: 1 + x + ... + x^10 nu are rădăcini reale
x = sp.symbols("x")
radacini_reale = sp.real_roots(sp.Poly(sum(x**k for k in range(11)), x))
print("rădăcini reale:", radacini_reale)

# fără independență se poate: împărțim 1/11 egal între perechile cu suma s
cate = {s: sum(1 for i in range(1, 7) if 1 <= s - i <= 6) for s in range(2, 13)}
comun = {(i, j): F(1, 11) / cate[i + j] for i in range(1, 7) for j in range(1, 7)}
sume = {s: sum(p for (i, j), p in comun.items() if i + j == s) for s in range(2, 13)}
print("zaruri dependente:", sorted(set(sume.values())))
# #endregion
