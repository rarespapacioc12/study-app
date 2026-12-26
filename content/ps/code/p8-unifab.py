# #region solutie
import sympy as sp

a, b = sp.symbols("a b", real=True)
sistem = [sp.Eq((a + b) / 2, 4), sp.Eq((b - a) ** 2 / 12, 3)]
solutii = [s for s in sp.solve(sistem, [a, b]) if s[0] < s[1]]   # avem nevoie de a < b
print("(a, b) =", solutii)
# #endregion
