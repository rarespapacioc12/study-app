# #region solutie
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(1)

def mers(d, betivi, pasi):
    """Pozițiile după 1, 2, ..., pasi, pe fiecare dintre cele d axe: d tablouri (betivi, pasi)."""
    directie = (2 * d * np.random.random((betivi, pasi))).astype(np.int8)     # una din cele 2d direcții
    axa, sens = directie // 2, 1 - 2 * (directie % 2)
    return [np.cumsum(sens * (axa == i), axis=1, dtype=np.int32) for i in range(d)]

# (a) câte 5 traiectorii de 100 de pași
fig = plt.figure(figsize=(11, 5))
plan, spatiu = fig.add_subplot(1, 2, 1), fig.add_subplot(1, 2, 2, projection="3d")
for desen, d in ((plan, 2), (spatiu, 3)):
    axe = [np.hstack([np.zeros((5, 1)), c]) for c in mers(d, 5, 100)]
    for i in range(5):
        desen.plot(*[c[i] for c in axe])
    desen.set_title("în plan" if d == 2 else "în spațiu")

# (b) proporția celor care au revenit în origine în primii n pași
BETIVI, LOT = 2000, 100
N_PASI = (100, 1000, 10_000)

def proportii(d):
    revenit = np.zeros(len(N_PASI))
    for _ in range(BETIVI // LOT):
        acasa = np.all([c == 0 for c in mers(d, LOT, max(N_PASI))], axis=0)
        revenit += [acasa[:, :n].any(axis=1).sum() for n in N_PASI]
    return revenit / BETIVI

rezultate = {d: proportii(d) for d in (1, 2, 3)}
print("n =", N_PASI)
for d, nume in ((1, "dreaptă"), (2, "plan"), (3, "spațiu")):
    print(f"{nume:8}", np.round(rezultate[d], 3))
plt.show()
# #endregion
