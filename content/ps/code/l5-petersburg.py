# #region solutie
import numpy as np
import matplotlib.pyplot as plt

def joaca(numar):
    """Câștigurile din mai multe jocuri: 2^(numărul de aruncări fără 6)."""
    u = 1 - np.random.random(numar)                     # în (0, 1]
    esecuri = np.floor(np.log(u) / np.log(5 / 6))       # P(esecuri >= j) = (5/6)^j
    return 2.0 ** esecuri

def faliment(c, w=100, simulari=10_000):
    """Proporția simulărilor în care nu mai putem plăti prețul c înainte de 10w."""
    avere = np.full(simulari, float(w))
    activi = np.arange(simulari)
    while activi.size:
        avere[activi] += joaca(activi.size) - c
        a = avere[activi]
        activi = activi[(a >= c) & (a < 10 * w)]
    return np.mean(avere < c)

# (a) sumele parțiale ale mediei cresc fără limită
for n in (10, 20, 40, 80):
    print(f"primii {n} termeni din E[X]: {sum((5/6)**(k-1) / 6 * 2**(k-1) for k in range(1, n+1)):.4g}")

# (b) probabilitatea de faliment, pe prețuri
np.random.seed(1)
preturi = [1, 2, 5, 10, 15, 20, 25, 30, 40, 50, 75, 100]
rezultate = [faliment(c) for c in preturi]
for c, r in zip(preturi, rezultate):
    print(f"c = {c:>3}: P(faliment) ≈ {r:.4f}")

plt.plot(preturi, rezultate, "o-")
plt.xlabel("prețul c al unui joc")
plt.ylabel("probabilitatea de faliment")
plt.grid(True)
plt.show()
# #endregion
