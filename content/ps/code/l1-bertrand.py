# #region solutie
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(1)
N = 1_000_000
LATURA = np.sqrt(3)          # latura triunghiului echilateral înscris în cercul de rază 1

def capete():
    """Metoda 1: două puncte uniforme pe cerc."""
    return 2 * np.pi * np.random.random(N), 2 * np.pi * np.random.random(N)

def din_mijloc(r, theta):
    """Unghiurile capetelor coardei al cărei mijloc are coordonatele polare (r, theta)."""
    phi = np.arccos(r)
    return theta - phi, theta + phi

def raza():
    """Metoda 2: mijlocul la distanță uniformă pe o rază aleasă la întâmplare."""
    return din_mijloc(np.random.random(N), 2 * np.pi * np.random.random(N))

def disc():
    """Metoda 3: mijlocul uniform în disc (puncte din pătrat, păstrate doar cele din disc)."""
    x, y = 2 * np.random.random(2 * N) - 1, 2 * np.random.random(2 * N) - 1
    bune = np.flatnonzero(x**2 + y**2 < 1)[:N]
    return din_mijloc(np.hypot(x[bune], y[bune]), np.arctan2(y[bune], x[bune]))

metode = {"două capete": (capete, 1 / 3), "punct pe rază": (raza, 1 / 2), "mijloc în disc": (disc, 1 / 4)}
estimari = {}
fig, axe = plt.subplots(2, 3, figsize=(12, 8))
for coloana, (nume, (alege, exact)) in enumerate(metode.items()):
    t1, t2 = alege()
    x, y = np.array([np.cos(t1), np.cos(t2)]), np.array([np.sin(t1), np.sin(t2)])
    lunga = np.hypot(x[0] - x[1], y[0] - y[1]) > LATURA
    estimari[nume] = lunga.mean()
    print(f"{nume}: simulat {estimari[nume]:.4f}, exact {exact:.4f}")

    sus, jos = axe[0, coloana], axe[1, coloana]
    for conditie, culoare in ((~lunga[:400], "magenta"), (lunga[:400], "green")):
        sus.plot(x[:, :400][:, conditie], y[:, :400][:, conditie], color=culoare, alpha=0.15)
    sus.set_aspect("equal"); sus.set_title(nume)
    jos.plot(np.cumsum(lunga[:10_000]) / np.arange(1, 10_001))
    jos.axhline(exact, color="red", linestyle="--"); jos.set_ylim(0, 1)
    jos.set_xlabel("număr de corzi"); jos.set_ylabel("frecvență relativă")
plt.tight_layout()
plt.show()
# #endregion
