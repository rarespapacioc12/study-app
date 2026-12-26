# #region solutie
from fractions import Fraction as F
import numpy as np
import matplotlib.pyplot as plt

def exact(n, k):
    """Probabilitatea de câștig dacă schimbi, cu n uși și k uși deschise."""
    return F(n - 1, n) * F(1, n - 1 - k)

def joc(n, k, jocuri):
    """Simulează jocul; întoarce frecvențele de câștig (păstrezi, schimbi)."""
    linii = np.arange(jocuri)
    masina = (n * np.random.random(jocuri)).astype(int)
    aleasa = (n * np.random.random(jocuri)).astype(int)

    # gazda deschide k uși la întâmplare, dar niciodată ușa aleasă sau mașina
    ordine = np.random.random((jocuri, n))
    ordine[linii, aleasa] = ordine[linii, masina] = np.inf
    deschise = np.argsort(ordine, axis=1)[:, :k]

    # jucătorul trece la întâmplare la una dintre ușile închise, diferită de prima alegere
    ordine = np.random.random((jocuri, n))
    ordine[linii, aleasa] = np.inf
    ordine[linii[:, None], deschise] = np.inf
    noua = ordine.argmin(axis=1)
    return (aleasa == masina).mean(), (noua == masina).mean()

np.random.seed(1)
JOCURI = 100_000
rezultate = {}
for n, k in ((3, 1), (10, 8), (10, 3), (100, 98)):
    rezultate[n, k] = joc(n, k, JOCURI)
    pastrez, schimb = rezultate[n, k]
    print(f"n = {n}, k = {k}: păstrezi {1 / n:.4f} (simulat {pastrez:.4f}), "
          f"schimbi {exact(n, k)} = {float(exact(n, k)):.4f} (simulat {schimb:.4f})")

k = np.arange(0, 9)
plt.plot(k, [float(exact(10, i)) for i in k], "o-", label="schimbi")
plt.axhline(1 / 10, color="red", linestyle="--", label="păstrezi")
plt.xlabel("uși deschise de gazdă, din 10"); plt.ylabel("probabilitatea de câștig"); plt.legend()
plt.show()
# #endregion
