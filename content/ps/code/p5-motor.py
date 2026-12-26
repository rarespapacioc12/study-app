# #region solutie
from fractions import Fraction as F
import numpy as np

p = F(1, 5)

def coada(n, p=p):
    """P(X > n): primele n site-uri nu conțin cuvântul."""
    return (1 - p) ** n

# (a) X ~ Geom(p)
media, varianta = 1 / p, (1 - p) / p**2

# (b) cel puțin 5 verificări înseamnă că primele 4 au eșuat
b = coada(4)

# (c) încă cel puțin 5, după 10 eșecuri: P(X > 14 | X > 10)
c = coada(14) / coada(10)

# (d) un pas reușește dacă măcar unul dintre motoare găsește cuvântul
p_doua = 1 - (1 - p) ** 2

print("a) media", media, " varianța", varianta)
print("b)", b, "=", float(b), "  c)", c)
print("d) Geom(", p_doua, "), media", 1 / p_doua)

# simulare
np.random.seed(1)
N = 1_000_000
def geometrica(p, N):
    return np.maximum(1, np.ceil(np.log(1 - np.random.random(N)) / np.log(1 - float(p))))
x, y = geometrica(p, N), geometrica(p, N)
pasi = np.minimum(x, y)
sim_media, sim_b = x.mean(), (x >= 5).mean()
sim_c, sim_d = (x[x > 10] >= 15).mean(), pasi.mean()
print("simulat:", sim_media, x.var(), sim_b, sim_c, sim_d)
# #endregion
