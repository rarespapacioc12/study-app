# #region solutie
import numpy as np

np.random.seed(1)
N = 1_000_000
u = np.random.random(N)

def F_unif(x, a, b): return np.clip((x - a) / (b - a), 0, 1)
def F_exp(x, lam): return np.where(x < 0, 0, 1 - np.exp(-lam * np.maximum(x, 0)))

a, b, lam = -1, 4, 2
y = a + (b - a) * u
x = -np.log(1 - u) / lam

def compara(date, F, puncte):
    """Proporția valorilor <= t față de F(t); întoarce cea mai mare diferență."""
    empiric = np.array([(date <= t).mean() for t in puncte])
    return abs(empiric - F(puncte)).max()

dif_unif = compara(y, lambda t: F_unif(t, a, b), np.linspace(-2, 5, 29))
dif_exp = compara(x, lambda t: F_exp(t, lam), np.linspace(-1, 4, 26))
print("diferențe maxime față de F:", dif_unif, dif_exp)
print("medii:", y.mean(), "(teoretic 1.5),", x.mean(), "(teoretic 0.5)")
# #endregion
