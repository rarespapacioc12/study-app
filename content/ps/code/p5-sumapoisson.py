# #region solutie
import sympy as sp

a, b = sp.symbols("alpha beta", positive=True)

def masa(lam, n): return sp.exp(-lam) * lam**n / sp.factorial(n)

def masa_sumei(n):
    """P(X + Y = n), sumând după valoarea k a lui X."""
    return sum(masa(a, k) * masa(b, n - k) for k in range(n + 1))

diferente = [sp.simplify(sp.expand(masa_sumei(n) - masa(a + b, n), power_exp=True)) for n in range(9)]
print("P(X+Y=n) minus masa Poisson(alpha+beta), n = 0..8:", diferente)
# #endregion
