# #region solutie
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(1)
N = 1_000_000

def cauchy(x0, g, N):
    """Transformarea inversă: x = x0 + g·tan(pi(U - 1/2))."""
    return x0 + g * np.tan(np.pi * (np.random.random(N) - 0.5))

def densitate(x, x0, g): return g / np.pi / (g**2 + (x - x0) ** 2)

x0, g = 1, 2
x = cauchy(x0, g, N)

# coada este grea: desenăm doar [x0 - 10g, x0 + 10g], dar împărțim la TOATE cele N valori
margini = np.linspace(x0 - 10 * g, x0 + 10 * g, 81)
numar, _ = np.histogram(x, margini)
inaltimi = numar / (N * np.diff(margini))
mijloc = (margini[:-1] + margini[1:]) / 2
abatere = abs(inaltimi - densitate(mijloc, x0, g)).max()
in_fereastra = numar.sum() / N
print("abaterea maximă dintre histogramă și densitate:", round(abatere, 4))
print("în fereastră:", in_fereastra, " mediana:", np.median(x), " cea mai mare valoare:", abs(x).max())

# media empirică nu se stabilizează, fiindcă E[X] nu există
for n in (1_000, 10_000, 100_000, 1_000_000):
    print(f"media primelor {n} valori: {x[:n].mean():.3f}")

plt.bar(mijloc, inaltimi, width=0.5, alpha=0.5, label="histogramă")
plt.plot(mijloc, densitate(mijloc, x0, g), "r", label="densitatea Cauchy(1; 2)")
plt.legend()
plt.show()
# #endregion
