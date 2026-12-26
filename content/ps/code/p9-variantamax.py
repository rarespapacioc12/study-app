# #region solutie
from fractions import Fraction as F
from itertools import product

def medie(d):    return sum(x * p for x, p in d.items())
def varianta(d): return sum(x * x * p for x, p in d.items()) - medie(d) ** 2

# toate repartițiile pe {0, 1/4, 1/2, 3/4, 1} cu probabilități multiple de 1/12
VALORI = [F(k, 4) for k in range(5)]
Q = 12
repartitii = [dict(zip(VALORI, (F(k, Q) for k in ks)))
              for ks in product(range(Q + 1), repeat=5) if sum(ks) == Q]

# (a) Var[X] <= mu(1 - mu) <= 1/4
print("repartiții:", len(repartitii))
print("(a) adevărat pentru toate:", all(varianta(d) <= medie(d) * (1 - medie(d)) <= F(1, 4) for d in repartitii))

# (b) cine atinge 1/4?
maxime = [{x: p for x, p in d.items() if p > 0} for d in repartitii if varianta(d) == F(1, 4)]
print("(b) Var = 1/4 pentru:", [{str(x): str(p) for x, p in d.items()} for d in maxime])

# (c) mutăm valorile în [a, b] = [-2, 5]: x -> a + (b - a) x
a, b = -2, 5
mutate = [{a + (b - a) * x: p for x, p in d.items()} for d in repartitii]
print("(c) maximul pe [-2, 5]:", max(map(varianta, mutate)), " (b - a)²/4 =", F((b - a) ** 2, 4))
# #endregion
