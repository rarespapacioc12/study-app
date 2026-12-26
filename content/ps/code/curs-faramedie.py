# #region solutie
from fractions import Fraction as F
import numpy as np
import matplotlib.pyplot as plt

def p(k):
    return F(1, 2**k)              # P(X = 2^k) = P(X = -2^k), pentru k >= 2

def masa_pana_la(K):
    return 2 * sum(p(k) for k in range(2, K + 1))

def suma_cu_modul(K):
    return 2 * sum(2**k * p(k) for k in range(2, K + 1))

def suma_trunchiata(K_neg, K_poz):
    """Suma valorilor între -2^K_neg și 2^K_poz, înmulțite cu probabilitățile."""
    return (sum(2**k * p(k) for k in range(2, K_poz + 1))
            - sum(2**k * p(k) for k in range(2, K_neg + 1)))

print("masa totală până la k=30:", float(masa_pana_la(30)))
print("suma cu modul, k până la 10, 100, 1000:", [int(suma_cu_modul(K)) for K in (10, 100, 1000)])
print("trunchiere simetrică:", suma_trunchiata(50, 50), "  cu 7 valori pozitive în plus:", suma_trunchiata(50, 57))

# mediile empirice nu se stabilizează
np.random.seed(1)
N = 100_000
u = np.random.random((5, N))
k = 2 + np.floor(-np.log2(1 - u))         # P(k >= j) = 2^-(j-2)
semn = np.where(np.random.random((5, N)) < 0.5, -1, 1)
medii = np.cumsum(semn * 2.0**k, axis=1) / np.arange(1, N + 1)
print("medii după", N, "de simulări:", np.round(medii[:, -1], 1))
plt.semilogx(np.arange(1, N + 1), medii.T)
plt.xlabel("numărul de simulări")
plt.ylabel("media empirică")
plt.show()
# #endregion
