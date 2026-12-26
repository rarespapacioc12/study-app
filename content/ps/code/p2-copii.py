# #region solutie
from itertools import product
import sympy as sp

p = sp.symbols("p", real=True)          # probabilitatea ca un copil să fie băiat
omega = list(product("bf", repeat=3))

def P(eveniment, x):
    return sp.expand(sum(sp.prod([x if c == "b" else 1 - x for c in w]) for w in omega if eveniment(w)))

A = lambda w: len(set(w)) == 1          # toți de același sex
B = lambda w: w.count("b") <= 1         # cel mult un băiat
C = lambda w: len(set(w)) == 2          # cel puțin un băiat și cel puțin o fată

def abatere(X, Y, x):
    """P(X ∩ Y) - P(X)P(Y): zero exact când X și Y sunt independente."""
    return sp.factor(P(lambda w: X(w) and Y(w), x) - P(X, x) * P(Y, x))

jumatate = sp.Rational(1, 2)
print("p = 1/2:", P(A, jumatate), P(B, jumatate), P(C, jumatate))
print("abateri la p = 1/2:", [abatere(X, Y, jumatate) for X, Y in ((A, B), (B, C), (A, C))])
ab, bc, ac = abatere(A, B, p), abatere(B, C, p), abatere(A, C, p)
print("A, B:", ab)
print("B, C:", bc)
print("A, C:", ac)
print("A și B independente pentru p în", sp.solveset(ab, p, sp.Interval(0, 1)))
# #endregion
