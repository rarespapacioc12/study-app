# #region solutie
from fractions import Fraction as F
from itertools import product

omega = list(product(range(1, 7), repeat=2))
A = {(i, j) for i, j in omega if i in (1, 2, 3)}
B = {(i, j) for i, j in omega if i in (3, 4, 5)}
C = {(i, j) for i, j in omega if i + j == 9}

def P(eveniment):
    return F(len(eveniment), 36)

triplu, produs = P(A & B & C), P(A) * P(B) * P(C)
print("P(A∩B∩C) =", triplu, " P(A)P(B)P(C) =", produs)
perechi = {"A, B": (A, B), "A, C": (A, C), "B, C": (B, C)}
for nume, (X, Y) in perechi.items():
    print(nume, ":", sorted(X & Y), P(X & Y), "față de", P(X) * P(Y))
# #endregion
