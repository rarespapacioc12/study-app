# #region solutie
import numpy as np
import sympy as sp

def exact(a):   return np.exp(-a)          # P(X >= a), X ~ Exp(1)
def markov(a):  return 1 / a               # E[X] = 1
def cebasev(a): return 1 / (a - 1) ** 2    # Var[X] = 1, pentru a > 1

# (a)
print(" a   exact    Markov   Cebâșev")
for a in (2, 3, 5):
    print(f"{a:2}  {exact(a):.4f}   {markov(a):.4f}   {cebasev(a):.4f}")

# (b) 1/(a-1)^2 < 1/a  <=>  (a-1)^2 > a, adică în afara rădăcinilor
t = sp.symbols("t")
radacini = sorted(sp.solve((t - 1) ** 2 - t, t))
prag = radacini[1]
print("(b) rădăcinile:", radacini, " prag ≈", round(float(prag), 4))

# (c) de câte ori depășesc marginile valoarea exactă
for a in (5, 10, 20):
    print(f"a = {a}: Markov/exact = {markov(a) / exact(a):.1f}, Cebâșev/exact = {cebasev(a) / exact(a):.1f}")
# #endregion
