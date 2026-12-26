# #region solutie
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(1)
N = 1_000_000

def exponentiala(lam, N):
    """Transformarea inversă: F(x) = 1 - exp(-lam x) = U dă x = -ln(1 - U)/lam."""
    return -np.log(1 - np.random.random(N)) / lam

def densitate(x, lam): return lam * np.exp(-lam * x)

lam = 1.5
x = exponentiala(lam, N)
print("media", x.mean(), "față de", 1 / lam, "  varianța", x.var(), "față de", 1 / lam**2)

margini = np.linspace(0, 4, 41)
numar, _ = np.histogram(x, margini)
inaltimi = numar / (N * np.diff(margini))      # frecvența împărțită la lățimea barei
mijloc = (margini[:-1] + margini[1:]) / 2
abatere = abs(inaltimi - densitate(mijloc, lam)).max()
print("abaterea maximă dintre histogramă și densitate:", round(abatere, 4))

plt.bar(mijloc, inaltimi, width=0.1, alpha=0.5, label="histogramă")
plt.plot(mijloc, densitate(mijloc, lam), "r", label="densitatea Exp(1.5)")
plt.legend()
plt.show()
# #endregion
