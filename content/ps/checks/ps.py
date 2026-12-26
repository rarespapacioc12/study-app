"""Funcții de verificare pentru Probabilități și Statistică.

Calculele discrete se fac exact, cu fracții. O repartiție discretă este un dicționar {valoare: probabilitate}; un vector aleator are ca valori tupluri.
"""
from fractions import Fraction as F
from itertools import product, permutations, combinations, accumulate
from math import comb, factorial, exp, log, sqrt, pi, e, inf, ceil, floor, sin, cos, tan, atan, isclose
import numpy as np

# ---- spații finite, cu experimente egal probabile
ZAR = range(1, 7)
def spatiu(*m): return list(product(*m))
def P(ev, omega, cond=None):
    """P(ev | cond) pe un spațiu finit cu probabilitate de numărare: P(lambda w: sum(w) == 7, spatiu(ZAR, ZAR))."""
    om = [w for w in omega if cond is None or cond(w)]
    return F(sum(1 for w in om if ev(w)), len(om))
def indep(omega, *evs):
    """Independența evenimentelor: verifică toate subfamiliile cu cel puțin două evenimente."""
    for r in range(2, len(evs) + 1):
        for s in combinations(evs, r):
            prod = F(1)
            for a in s: prod *= P(a, omega)
            if P(lambda w: all(a(w) for a in s), omega) != prod: return False
    return True
def sigma(omega, *gen):
    """σ-algebra generată de mulțimile date, pe un spațiu finit."""
    om = frozenset(omega); S = {frozenset(), om, *map(frozenset, gen)}
    while True:
        N = S | {om - a for a in S} | {a | b for a in S for b in S}
        if N == S: return S
        S = N
def total(pr, cond): return sum(F(a) * F(b) for a, b in zip(pr, cond))
def bayes(pr, cond, i=0):
    """P(B_i | A), din P(B_k) și P(A | B_k)."""
    return F(pr[i]) * F(cond[i]) / total(pr, cond)

# ---- repartiții discrete
def rep(d):
    """Repartiție din perechi sau dicționar; acceptă texte: rep({0: '1/3', 1: '2/3'})."""
    d = {k: (F(v) if not isinstance(v, float) else v) for k, v in dict(d).items()}
    assert abs(float(sum(d.values())) - 1) < 1e-9, sum(d.values())
    return d
def unif(vals): vals = list(vals); return {v: F(1, len(vals)) for v in vals}
zar = unif(ZAR)
def bernoulli(p): return {0: 1 - F(p), 1: F(p)}
def bin(n, p): p = F(p); return {k: comb(n, k) * p**k * (1 - p)**(n - k) for k in range(n + 1)}
def geom(p, k): return (1 - p)**(k - 1) * p
def poisson(l, k): return exp(-l) * l**k / factorial(k)
def f(g, d):
    """Repartiția lui g(X)."""
    r = {}
    for x, p in d.items(): r[g(x)] = r.get(g(x), 0) + p
    return dict(sorted(r.items()))
def indep2(*ds):
    """Repartiția vectorului cu componente independente."""
    r = {}
    for t in product(*[d.items() for d in ds]):
        p = F(1)
        for _, q in t: p *= q
        r[tuple(v for v, _ in t)] = p
    return r
def suma(*ds):
    r = {0: F(1)}
    for d in ds:
        n = {}
        for a, p in r.items():
            for b, q in d.items(): n[a + b] = n.get(a + b, 0) + p * q
        r = n
    return dict(sorted(r.items()))
def E(d, g=lambda x: x): return sum(g(x) * p for x, p in d.items())
def Var(d, g=lambda x: x): return E(d, lambda x: g(x)**2) - E(d, g)**2
def marg(d, i): return f(lambda t: t[i], d)
def Cov(d): return E(d, lambda t: t[0] * t[1]) - E(marg(d, 0)) * E(marg(d, 1))
def rho(d): return float(Cov(d)) / sqrt(Var(marg(d, 0)) * Var(marg(d, 1)))
def sunt_indep(d):
    a, b = marg(d, 0), marg(d, 1)
    return all(d.get((x, y), 0) == a[x] * b[y] for x in a for y in b)
def Pd(d, ev): return sum(p for x, p in d.items() if ev(x))
def Frep(d, x): return Pd(d, lambda v: v <= x)
def geo(d): return exp(sum(float(p) * log(x) for x, p in d.items()))   # media geometrică (BEV)

# ---- continue
def Phi(z):
    from scipy.special import ndtr
    return float(ndtr(z))
def Phi4(z): return round(Phi(z), 4)   # valoarea din tabelul Z, cu 4 zecimale
def Phiinv(p):
    from scipy.special import ndtri
    return float(ndtri(p))
def integ(g, a, b):
    from scipy.integrate import quad
    return quad(g, a, b, limit=500)[0]
def n_ceb(var, eps, alfa):
    """Cel mai mic n cu var/(n·eps²) ≤ alfa (exact: date ca text sau fracții)."""
    return ceil(F(var) / (F(alfa) * F(eps)**2))
def n_tlc(var, eps, z): return ceil(round(float(var) * z * z / eps**2, 9))
def r(x, k=4): return round(float(x), k)
