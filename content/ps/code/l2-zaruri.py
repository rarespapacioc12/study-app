# #region solutie
from fractions import Fraction as F
from itertools import product
import numpy as np
import matplotlib.pyplot as plt

ZARURI = {"roșu": (2, 2, 2, 5, 5, 5), "verde": (3, 3, 3, 3, 3, 6), "negru": (1, 4, 4, 4, 4, 4)}

def bate(x, y):
    """Probabilitatea ca zarul x să dea un număr mai mare decât zarul y."""
    return F(sum(a > b for a, b in product(ZARURI[x], ZARURI[y])), 36)

# doi jucători: al doilea alege cel mai bun răspuns la alegerea primului
raspuns = {}
for primul in ZARURI:
    al_doilea = max((z for z in ZARURI if z != primul), key=lambda z: bate(z, primul))
    raspuns[primul] = (al_doilea, bate(al_doilea, primul))

# trei jucători: câștigă numărul cel mai mare (nu există egalități, zarurile nu au numere comune)
trei = {z: F(0) for z in ZARURI}
for fete in product(*ZARURI.values()):
    castigator = list(ZARURI)[fete.index(max(fete))]
    trei[castigator] += F(1, 216)

# simulare: fețele alese cu np.random.random()
np.random.seed(1)
N = 1_000_000
arunca = {z: np.array(f)[(6 * np.random.random(N)).astype(int)] for z, f in ZARURI.items()}

for primul, (z, p) in raspuns.items():
    print(f"primul ia {primul}, al doilea ia {z}: {p} = {float(p):.4f}, simulat {np.mean(arunca[z] > arunca[primul]):.4f}")
toate = np.array(list(arunca.values()))
sim_trei = {z: np.mean(toate.argmax(axis=0) == i) for i, z in enumerate(ZARURI)}
for z in ZARURI:
    print(f"trei jucători, {z}: {trei[z]} = {float(trei[z]):.4f}, simulat {sim_trei[z]:.4f}")

plt.bar(np.arange(3) - 0.2, [float(p) for p in trei.values()], 0.4, label="exact")
plt.bar(np.arange(3) + 0.2, list(sim_trei.values()), 0.4, label="simulat")
plt.xticks(range(3), list(ZARURI)); plt.title("trei jucători"); plt.legend()
plt.show()
# #endregion
