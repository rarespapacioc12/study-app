# #region solutie
from math import comb, exp, factorial

lam = 3

def binomiala(n, k): return comb(n, k) * (lam / n) ** k * (1 - lam / n) ** (n - k)
def poisson(k): return exp(-lam) * lam**k / factorial(k)

def cel_putin_5(masa): return 1 - sum(masa(k) for k in range(5))

for n, bucata in ((60, "minute"), (3600, "secunde"), (3_600_000, "milisecunde")):
    print(f"ora împărțită în {n} {bucata}: {cel_putin_5(lambda k: binomiala(n, k)):.6f}")
print(f"limita, Poisson(3): {cel_putin_5(poisson):.6f}")
# #endregion
