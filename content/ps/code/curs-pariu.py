# #region solutie
from fractions import Fraction as F
from math import comb
import numpy as np
import matplotlib.pyplot as plt

SUS, JOS = F(3, 2), F(3, 5)          # +50% și -40%

def fara_pierdere(n):
    """Probabilitatea ca după n jocuri să avem cel puțin suma de la început."""
    bune = [k for k in range(n + 1) if SUS**k * JOS**(n - k) >= 1]
    return F(sum(comb(n, k) for k in bune), 2**n), min(bune)

media_un_joc = (SUS + JOS) / 2
geometrica = float(SUS * JOS) ** 0.5
print("media factorului:", media_un_joc, "  media geometrică:", round(geometrica, 4))
for n in (1, 10, 100, 1000):
    p, k = fara_pierdere(n)
    print(f"n={n}: media averii {float(media_un_joc)**n:.4g}, "
          f"P(nu pierdem) = {float(p):.4g} (cel puțin {k} capete)")

np.random.seed(1)
factori = np.where(np.random.random((10_000, 100)) < 0.5, 1.5, 0.6)
avere = np.cumprod(factori, axis=1)
simulat = np.mean(avere[:, -1] >= 1)
mediana = np.median(avere[:, -1])
print("simulat, n=100: P(nu pierdem) =", simulat, "  mediana averii =", round(mediana, 5))

plt.semilogy(avere[:50].T, color="tab:blue", alpha=0.2)
plt.semilogy(1.05 ** np.arange(1, 101), "r", label="media: 1,05^n")
plt.semilogy(geometrica ** np.arange(1, 101), "k--", label="media geometrică^n")
plt.xlabel("jocuri")
plt.ylabel("averea (scară logaritmică)")
plt.legend()
plt.show()
# #endregion
