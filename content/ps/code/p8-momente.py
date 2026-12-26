# #region solutie
import sympy as sp

x, lam = sp.symbols("x lambda", positive=True)
p = lam * sp.exp(-lam * x)
coada = sp.exp(-lam * x)      # -coada este o primitivă a lui p

def prin_parti(f):
    """∫ f·p = [-f·coada] + ∫ f'·coada, pe [0, ∞)."""
    margine = sp.limit(-f * coada, x, sp.oo) - (-f * coada).subs(x, 0)
    return margine + sp.integrate(sp.diff(f, x) * coada, (x, 0, sp.oo))

media = sp.simplify(prin_parti(x))
moment2 = sp.simplify(prin_parti(x**2))
varianta = sp.simplify(moment2 - media**2)
print("E[X] =", media, "  E[X^2] =", moment2, "  Var[X] =", varianta)
# #endregion
