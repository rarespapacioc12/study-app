# #region solutie
import numpy as np
import matplotlib.pyplot as plt
from time import perf_counter

np.random.seed(1)

def cu_bucla(n, p):
    """Câte capete apar, cu o singură aruncare la fiecare pas."""
    capete = 0
    for _ in range(n):
        if np.random.random() < p:
            capete += 1
    return capete

def vectorizat(n, p):
    """Numărul de capete după fiecare aruncare, fără buclă."""
    return np.cumsum(np.random.random(n) < p)

rezultate = {}
for nume, p in (("cinstită", 1 / 2), ("măsluită", 3 / 4)):
    capete = cu_bucla(10_000, p)                      # (a)

    N = 1_000_000                                     # (b), (c)
    start = perf_counter(); cu_bucla(N, p); durata_bucla = perf_counter() - start
    start = perf_counter(); evolutie = vectorizat(N, p); durata_vector = perf_counter() - start

    n = np.arange(1, N + 1)
    frecventa, diferenta = evolutie / n, evolutie - n * p
    rezultate[nume] = (capete, frecventa[-1], diferenta[-1], durata_bucla, durata_vector)
    print(f"{nume}: {capete} capete din 10000; după {N} aruncări frecvența este {frecventa[-1]:.4f}, "
          f"iar diferența {diferenta[-1]:.0f}; bucla {durata_bucla:.2f} s, vectorizat {durata_vector:.3f} s")

    fig, (sus, jos) = plt.subplots(2, 1, figsize=(9, 7))
    sus.semilogx(n, frecventa); sus.axhline(p, color="red", linestyle="--")
    sus.set_ylabel("frecvența relativă"); sus.set_title(f"moneda {nume}")
    jos.plot(n, diferenta); jos.axhline(0, color="red", linestyle="--")
    jos.plot(n, 2 * np.sqrt(n * p * (1 - p)), color="gray"); jos.plot(n, -2 * np.sqrt(n * p * (1 - p)), color="gray")
    jos.set_xlabel("n"); jos.set_ylabel(f"capete - {p}·n")
plt.show()
# #endregion
