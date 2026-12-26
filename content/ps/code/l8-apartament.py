# #region solutie
import numpy as np
import matplotlib.pyplot as plt

def castig(n, k):
    """Respingi primele k apartamente, apoi îl iei pe primul mai bun decât toate cele văzute."""
    return 1 / n if k == 0 else k / n * sum(1 / j for j in range(k, n))

def prag_optim(n):
    return max(range(n), key=lambda k: castig(n, k))

def optim(p):
    """Cea mai bună strategie posibilă, când numărul de apartamente N este aleator: p[m] = P(N = m).

    Merge înapoi, de la ultimul apartament. Întoarce probabilitatea de câștig și pozițiile
    la care merită acceptat un apartament care este cel mai bun de până acum."""
    M = len(p) - 1
    accept = [0.0] + [sum(p[m] * i / m for m in range(i, M + 1)) for i in range(1, M + 1)]
    continui, pozitii = 0.0, []
    for i in range(M, 0, -1):
        if accept[i] >= continui:
            pozitii.append(i)
        continui = max(accept[i], continui) / i + (1 - 1 / i) * continui
    return continui, pozitii[::-1]

def simulare(n_apartamente, k, M):
    """Frecvența succesului; n_apartamente conține numărul de apartamente din fiecare repetare."""
    linii = np.arange(len(n_apartamente))
    nota = np.random.random((len(linii), M))                 # nota mai mică = apartament mai bun
    nota[np.arange(M) >= n_apartamente[:, None]] = 2         # apartamente care nu există
    mai_bun = nota[:, k:] < nota[:, :k].min(axis=1, keepdims=True)
    ales = k + mai_bun.argmax(axis=1)                        # primul mai bun decât cele k respinse
    return (mai_bun.any(axis=1) & (nota[linii, ales] == nota.min(axis=1))).mean()

np.random.seed(1)
REPETARI = 50_000

# (a) n = 30
n = 30
k_opt = prag_optim(n)
sim_a = simulare(np.full(REPETARI, n), k_opt, n)
print(f"n = {n}: respingi {k_opt}, câștigi cu {castig(n, k_opt):.4f} (simulat {sim_a:.4f}); "
      f"optim dintre toate strategiile: {optim([0] * n + [1])[0]:.4f}")

# (b) n mare
for m in (10, 100, 1000):
    k = prag_optim(m)
    print(f"n = {m}: k/n = {k / m:.4f}, P = {castig(m, k):.4f}   (1/e = {1 / np.e:.4f})")

# (c) N uniform pe {1, ..., 100}
M = 100
uniform = [0] + [1 / M] * M
p_c, pozitii = optim(uniform)
k_c = pozitii[0] - 1
nr = 1 + (M * np.random.random(REPETARI)).astype(int)
sim_c = simulare(nr, k_c, M)
print(f"N uniform pe 1..{M}: respingi {k_c}, câștigi cu {p_c:.4f} (simulat {sim_c:.4f}); 2/e² = {2 / np.e**2:.4f}")

# (c) cu N = 3 sau N = 100, la fel de probabile, strategia optimă nu mai este „cu prag”
insule = [0] * 101
insule[3] = insule[100] = 1 / 2
p_insule, poz_insule = optim(insule)
sarite = [i for i in range(poz_insule[0], 101) if i not in poz_insule]
print(f"N = 3 sau 100: accepți la pozițiile {poz_insule[0]}-{sarite[0] - 1} și {sarite[-1] + 1}-100, câștigi cu {p_insule:.4f}")

k = np.arange(n)
plt.plot(k, [castig(n, i) for i in k], "o-", label="exact")
plt.plot(k[1:], [simulare(np.full(REPETARI, n), i, n) for i in k[1:]], "r.", label="simulat")
plt.axvline(k_opt, color="green", linestyle="--", label=f"k = {k_opt}")
plt.xlabel("apartamente respinse din start"); plt.ylabel("probabilitatea de succes"); plt.legend()
plt.show()
# #endregion
