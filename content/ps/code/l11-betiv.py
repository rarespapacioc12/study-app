# #region solutie
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection

PASI, BETIVI = 20, 10_000
np.random.seed(1)

def pasi_simpli(forma):                      # ±1, cu probabilitățile 1/2 și 1/2
    return np.where(np.random.random(forma) < 0.5, -1, 1)

def pasi_lenesi(forma):                      # -1, 0, 1 cu probabilitățile 1/4, 1/2, 1/4
    u = np.random.random(forma)
    return np.where(u < 0.25, -1, np.where(u < 0.5, 1, 0))

def traiectorii(pasi):
    poz = np.cumsum(pasi((BETIVI, PASI)), axis=1)
    return np.hstack([np.zeros((BETIVI, 1), int), poz])      # pleacă din 0

def densitate(x, varianta):
    return np.exp(-x ** 2 / (2 * varianta)) / np.sqrt(2 * np.pi * varianta)

simplu, lenes = traiectorii(pasi_simpli), traiectorii(pasi_lenesi)

# varianța unui pas este 1, respectiv 1/2; pozițiile finale sunt din 2 în 2, respectiv din 1 în 1
x = np.linspace(-20, 20, 400)
fig, ax = plt.subplots(2, 2, figsize=(11, 7))
for rand, (nume, poz, var_pas, latime) in enumerate([("simplu", simplu, 1, 2), ("leneș", lenes, 0.5, 1)]):
    timp = np.broadcast_to(np.arange(PASI + 1), poz.shape)
    ax[rand, 0].add_collection(LineCollection(np.stack([timp, poz], axis=2), color="steelblue", alpha=0.02))
    ax[rand, 0].set_ylim(-20, 20)
    ax[rand, 0].plot(poz[0], color="red")
    ax[rand, 0].set_title(f"Mersul {nume}: {BETIVI} de traiectorii")
    final, v = poz[:, -1], PASI * var_pas
    margini = np.arange(-20 - latime / 2, 20 + latime, latime)      # câte o poziție în fiecare bară
    ax[rand, 1].hist(final, bins=margini, density=True, alpha=0.5)
    ax[rand, 1].plot(x, densitate(x, v), color="red")
    ax[rand, 1].set_title(f"Pozițiile finale și N(0, {v:g})")
    print(f"{nume}: media {final.mean():.3f}, varianța {final.var():.2f} (teoretic {v:g}),"
          f" P(S = 0) ≈ {np.mean(final == 0):.4f}, latime·densitate(0) = {latime * densitate(0, v):.4f}")
plt.tight_layout()
plt.show()
# #endregion
