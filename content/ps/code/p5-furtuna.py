# #region solutie
from math import comb, exp, factorial

n, p = 4000, 1 / 800
lam = n * p   # 5

def binomiala(k): return comb(n, k) * p**k * (1 - p) ** (n - k)
def poisson(k): return exp(-lam) * lam**k / factorial(k)

def cel_mult(masa, k): return sum(masa(j) for j in range(k + 1))

print("            exact     Poisson")
print("P(X = 10)", round(binomiala(10), 5), round(poisson(10), 5))
print("P(X < 3) ", round(cel_mult(binomiala, 2), 5), round(cel_mult(poisson, 2), 5))

def rezerve(masa, nivel=0.95):
    """Cel mai mic r cu P(X <= r) >= nivel."""
    r = 0
    while cel_mult(masa, r) < nivel: r += 1
    return r

for r in (8, 9):
    print(f"P(X <= {r})", round(cel_mult(binomiala, r), 5), round(cel_mult(poisson, r), 5))
print("rezerve:", rezerve(binomiala), "exact,", rezerve(poisson), "cu Poisson")
# #endregion
