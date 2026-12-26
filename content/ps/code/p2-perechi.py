# #region solutie
from fractions import Fraction as F
from itertools import product

omega = list(product(range(1, 7), repeat=2))

def P(eveniment):
    return F(sum(eveniment(i, j) for i, j in omega), 36)

A = lambda i, j: i % 2 == 0
B = lambda i, j: j % 2 == 0
C = lambda i, j: (i + j) % 2 == 0

def si(*evenimente):
    return lambda i, j: all(E(i, j) for E in evenimente)

print("P(A), P(B), P(C) =", P(A), P(B), P(C))
print("P(A∩B), P(A∩C), P(B∩C) =", P(si(A, B)), P(si(A, C)), P(si(B, C)))
triplu, produs = P(si(A, B, C)), P(A) * P(B) * P(C)
print("P(A∩B∩C) =", triplu, " față de produsul", produs)
# #endregion
