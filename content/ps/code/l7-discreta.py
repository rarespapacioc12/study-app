# #region solutie
import numpy as np
import matplotlib.pyplot as plt

def discreta(valori, prob, marime):
    """Simulează o variabilă cu tabloul (valori, prob), pornind de la np.random.random()."""
    praguri = np.cumsum(prob)                 # p1, p1+p2, ..., 1
    praguri[-1] = 1                           # elimină eroarea de rotunjire
    u = np.random.random(marime)
    k = np.searchsorted(praguri, u, side="right")   # câte praguri sunt <= u
    return np.asarray(valori)[k]

np.random.seed(1)
N = 100_000
valori = [1, 3, 5, 8]
prob = [0.1, 0.4, 0.3, 0.2]
date = discreta(valori, prob, N)

frecvente = [np.mean(date == v) for v in valori]
for v, p, f in zip(valori, prob, frecvente):
    print(f"x = {v}: teoretic {p:.4f}, simulat {f:.4f}")

plt.bar(valori, frecvente, width=0.6, alpha=0.6, label="frecvențe simulate")
plt.plot(valori, prob, "ro", label="funcția de masă")
plt.xlabel("x")
plt.ylabel("probabilitate")
plt.legend()
plt.show()
# #endregion
