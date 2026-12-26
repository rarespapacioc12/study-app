# #region solutie
from fractions import Fraction as F
import numpy as np
import matplotlib.pyplot as plt

p_spam = F(30, 100)
# (P(cuvânt | spam), P(cuvânt | normal))
loterie, castig = (F(80, 100), F(5, 100)), (F(76, 100), F(34, 1000))

def spam_stiind(p_daca_spam, p_daca_normal):
    """Bayes: P(spam | observație)."""
    sus = p_daca_spam * p_spam
    return sus / (sus + p_daca_normal * (1 - p_spam))

# pentru fiecare tip (0 = spam, 1 = normal), prezențele celor două cuvinte sunt independente
doar_l = [loterie[t] * (1 - castig[t]) for t in (0, 1)]
doar_c = [(1 - loterie[t]) * castig[t] for t in (0, 1)]
exact = {"loterie": spam_stiind(*loterie),
         "ambele": spam_stiind(*[loterie[t] * castig[t] for t in (0, 1)]),
         "exact unul": spam_stiind(*[doar_l[t] + doar_c[t] for t in (0, 1)]),
         "doar loterie": spam_stiind(*doar_l),
         "doar câștig": spam_stiind(*doar_c),
         "niciunul": spam_stiind(*[(1 - loterie[t]) * (1 - castig[t]) for t in (0, 1)])}

np.random.seed(1)
N = 1_000_000
spam = np.random.random(N) < float(p_spam)
L = np.random.random(N) < np.where(spam, float(loterie[0]), float(loterie[1]))
C = np.random.random(N) < np.where(spam, float(castig[0]), float(castig[1]))
cazuri = {"loterie": L, "ambele": L & C, "exact unul": L ^ C,
          "doar loterie": L & ~C, "doar câștig": C & ~L, "niciunul": ~L & ~C}
simulat = {nume: spam[caz].mean() for nume, caz in cazuri.items()}

for nume, p in exact.items():
    print(f"P(spam | {nume}) = {p} = {float(p):.4f}, simulat {simulat[nume]:.4f}")

plt.bar(np.arange(6) - 0.2, [float(p) for p in exact.values()], 0.4, label="exact")
plt.bar(np.arange(6) + 0.2, list(simulat.values()), 0.4, label="simulat")
plt.axhline(0.3, color="gray", linestyle="--", label="înainte de a citi mailul")
plt.xticks(range(6), list(exact)); plt.ylabel("P(spam | ...)"); plt.legend()
plt.show()
# #endregion
