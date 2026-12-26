# #region solutie
import numpy as np
import matplotlib.pyplot as plt

RANDAMENT = np.array([0.5, 0.05, -0.5])
PROB = np.array([1 / 6, 4 / 6, 1 / 6])

def medii(f):
    """Media aritmetică și cea geometrică ale factorului 1 + f·R."""
    factor = 1 + f * RANDAMENT
    return np.sum(PROB * factor), np.exp(np.sum(PROB * np.log(factor)))

def simuleaza(f, pariuri=300, rulari=1000):
    """Averea după fiecare pariu, pornind de la 1, pe mai multe rulări."""
    zar = 1 + (6 * np.random.random((rulari, pariuri))).astype(int)
    r = np.where(zar == 6, 0.5, np.where(zar == 1, -0.5, 0.05))
    return np.cumprod(1 + f * r, axis=1)

np.random.seed(1)
kelly = (2 * np.sqrt(31) - 10) / 3                  # (c), din anularea derivatei
grila = np.linspace(0, 0.99, 9901)
kelly_numeric = grila[np.argmax([medii(f)[1] for f in grila])]
print(f"(c) punctul Kelly: exact {kelly:.4f}, numeric {kelly_numeric:.4f}")

averi = {f: simuleaza(f) for f in (1, 0.4, kelly)}
fig, axe = plt.subplots(1, 3, figsize=(14, 4), sharey=True)
for ax, (f, a) in zip(axe, averi.items()):
    ma, mg = medii(f)
    print(f"f = {f:.4f}: aritmetică {ma:.4f}, geometrică {mg:.4f}, geometrică^300 = {mg**300:.4g}, "
          f"mediana simulată {np.median(a[:, -1]):.4g}, pierd {np.mean(a[:, -1] < 1):.1%}")
    ax.semilogy(a[:100].T, color="tab:blue", alpha=0.1)
    ax.semilogy(ma ** np.arange(1, 301), "r", label="aritmetică^n")
    ax.semilogy(mg ** np.arange(1, 301), "k--", label="geometrică^n")
    ax.set_title(f"f = {f:.3f}")
    ax.legend()
plt.show()
# #endregion
