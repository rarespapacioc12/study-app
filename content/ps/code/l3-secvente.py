# #region solutie
import numpy as np
import matplotlib.pyplot as plt
from fractions import Fraction as F

def probabilitati(n, r):
    """a[m] = probabilitatea ca în m aruncări să apară cel puțin r capete consecutive."""
    a = [F(0)] * (n + 1)                       # a[0] = ... = a[r-1] = 0
    for m in range(r, n + 1):
        # prima pajură apare la aruncarea i (i = 1, ..., r) sau primele r aruncări sunt cap
        a[m] = sum(F(1, 2**i) * a[m - i] for i in range(1, r + 1)) + F(1, 2**r)
    return a

def frecventa(n, r, siruri):
    """Simulare: câte dintre șirurile aleatoare conțin r capete consecutive."""
    cap = np.random.random((siruri, n)) < 0.5
    porniri = np.ones((siruri, n - r + 1), dtype=bool)
    for j in range(r):
        porniri &= cap[:, j:n - r + 1 + j]     # capete pe pozițiile i, i+1, ..., i+r-1
    return porniri.any(axis=1).mean()

np.random.seed(1)
SIRURI = 10_000
rezultate = {}
for r in (3, 4):
    exact = probabilitati(20, r)[20]
    rezultate[r] = (exact, frecventa(20, r, SIRURI))
    print(f"{r} capete consecutive în 20 de aruncări: {exact} = {float(exact):.4f}, simulat {rezultate[r][1]:.4f}")

for r in (3, 4):
    plt.plot([float(p) for p in probabilitati(100, r)], label=f"{r} capete consecutive")
plt.xlabel("n"); plt.ylabel("P(A_n)"); plt.legend()
plt.show()
# #endregion
