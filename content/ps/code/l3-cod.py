# #region solutie
from fractions import Fraction as F
import numpy as np
import matplotlib.pyplot as plt

p_bug = F(75, 100)
p_acc_bug, p_acc_bun = F(5, 100), F(98, 100)      # P(acceptat | bug), P(acceptat | fără bug)

# (a) exact
p_acc = p_acc_bug * p_bug + p_acc_bun * (1 - p_bug)
exact = {"bug | acceptat": p_acc_bug * p_bug / p_acc,
         "fără bug | acceptat": p_acc_bun * (1 - p_bug) / p_acc,
         "bug | respins": (1 - p_acc_bug) * p_bug / (1 - p_acc),
         "fără bug | respins": (1 - p_acc_bun) * (1 - p_bug) / (1 - p_acc)}

# (b) simulare
np.random.seed(1)
N = 100_000
bug = np.random.random(N) < float(p_bug)
acceptat = np.random.random(N) < np.where(bug, float(p_acc_bug), float(p_acc_bun))

# frecvența condiționată = media peste codurile care îndeplinesc condiția
simulat = {"bug | acceptat": bug[acceptat].mean(),
           "fără bug | acceptat": (~bug)[acceptat].mean(),
           "bug | respins": bug[~acceptat].mean(),
           "fără bug | respins": (~bug)[~acceptat].mean()}

print("P(acceptat) =", p_acc, " simulat", acceptat.mean())
for nume, p in exact.items():
    print(f"P({nume}) = {p} = {float(p):.4f}, simulat {simulat[nume]:.4f}")

plt.plot(np.cumsum(bug[acceptat]) / np.arange(1, acceptat.sum() + 1), label="simulat")
plt.axhline(float(exact["bug | acceptat"]), color="red", linestyle="--", label="exact")
plt.xlabel("număr de coduri acceptate"); plt.ylabel("P(bug | acceptat)"); plt.legend()
plt.show()
# #endregion
