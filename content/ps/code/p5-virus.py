# #region solutie
from fractions import Fraction as F
import matplotlib.pyplot as plt

p, q = F(4, 10), F(3, 10)              # probabilitatea ca fiecare fișier să fie corupt
masa = {0: (1 - p) * (1 - q),
        1: p * (1 - q) + (1 - p) * q,
        2: p * q}

def repartitie(x):                     # F(x) = P(X <= x)
    return sum(prob for v, prob in masa.items() if v <= x)

media = sum(v * prob for v, prob in masa.items())
varianta = sum(v**2 * prob for v, prob in masa.items()) - media**2
print("(a)", {v: float(prob) for v, prob in masa.items()})
print("(b) F(-1), F(0), F(0.5), F(1), F(2):", [float(repartitie(x)) for x in (-1, 0, 0.5, 1, 2)])
print("(c) E[X] =", float(media), " Var[X] =", float(varianta))

praguri = [-1, 0, 1, 2, 3]
for st, dr in zip(praguri, praguri[1:]):          # câte o treaptă pe fiecare interval [st, dr)
    y = float(repartitie(st))
    plt.plot([st, dr], [y, y], "b")
    if st >= 0:
        plt.plot(st, y, "bo")                     # capătul stâng aparține treptei
plt.xlabel("x")
plt.ylabel("F(x)")
plt.show()
# #endregion
