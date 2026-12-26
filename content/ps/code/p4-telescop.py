# #region solutie
from fractions import Fraction as F
from scipy.special import zeta          # zeta(s) = suma 1/n^s, pentru s > 1

def p(n):
    return F(1, n * (n + 1))

def coada(n):                           # P(X > n), prin complementară
    return 1 - sum(p(k) for k in range(1, n + 1))

print("P(X > n):", [str(coada(n)) for n in range(1, 6)])

def partiala(f, N):                     # suma f(n) p(n), n = 1..N
    return sum(f(n) / (n * (n + 1)) for n in range(1, N + 1))

for N in (10**2, 10**4, 10**6):
    print(f"N={N}: suma pentru E[X] = {partiala(lambda n: n, N):.3f},"
          f"  pentru E[sqrt(X)] = {partiala(lambda n: n**0.5, N):.4f}")
radical = partiala(lambda n: n**0.5, 10**6)

def tabel(s):
    """C, E[Y] și Var[Y] pentru P(Y = n) = C n^(-s); None dacă nu există."""
    C = 1 / zeta(s)
    media = C * zeta(s - 1) if s > 2 else None
    varianta = C * zeta(s - 2) - media**2 if s > 3 else None
    return C, media, varianta

for s in (1.5, 2, 2.5, 3, 4, 5):
    print("s =", s, [None if v is None else round(float(v), 4) for v in tabel(s)])
# #endregion
