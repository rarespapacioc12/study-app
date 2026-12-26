# #region solutie
from fractions import Fraction as F
import numpy as np

medie, sigma, a = F(40), F(5), F(60)

markov = medie / a                        # P(X >= 60) <= E[X] / 60
cebasev = sigma**2 / (a - medie) ** 2     # P(|X - 40| >= 20) <= Var[X] / 20^2
interval = 1 - cebasev                    # P(20 < X < 60) >= 1 - Var[X] / 20^2
simetrica = cebasev / 2                   # cozile au aceeași probabilitate

print("(a) Markov:", markov, " Cebâșev:", cebasev)
print("(b) P(20 < X < 60) >=", interval)
print("(c) cu simetrie: P(X > 60) <=", simetrica)

# o repartiție care atinge marginea lui Cebâșev: 20 și 60, câte 1/32, iar 40 în rest
extrem = {20: F(1, 32), 40: F(15, 16), 60: F(1, 32)}
m = sum(x * p for x, p in extrem.items())
v = sum((x - m) ** 2 * p for x, p in extrem.items())
print("cazul extrem: media", m, " varianța", v, " P(X >= 60) =", extrem[60])

# trei modele cu media 40 și abaterea 5: cât de mare este, de fapt, P(X > 60)?
np.random.seed(1)
N = 1_000_000
U, V = np.random.random((2, N))
modele = {
    "uniformă": 40 + 5 * np.sqrt(12) * (U - 0.5),
    "triunghiulară": 40 + 5 * np.sqrt(6) * (U + V - 1),
    "35 + Exp": 35 - 5 * np.log(1 - U),
}
for nume, X in modele.items():
    print(f"{nume:14} media {X.mean():.2f}, abaterea {X.std():.2f}, P(X > 60) = {np.mean(X > 60):.5f}")
# #endregion
