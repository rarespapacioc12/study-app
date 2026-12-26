# #region solutie
from fractions import Fraction as F
import numpy as np

p_stie = F(1, 14)
p_corect = 1 * p_stie + F(1, 5) * (1 - p_stie)             # probabilitate totală
p_nu_stie_corect = F(1, 5) * (1 - p_stie) / p_corect       # Bayes

np.random.seed(1)
N = 1_000_000
stie = np.random.random(N) < 1 / 14
corect = stie | (np.random.random(N) < 1 / 5)
sim = corect.mean(), (~stie)[corect].mean()

print(f"P(corect) = {p_corect} = {float(p_corect):.4f}, simulat {sim[0]:.4f}")
print(f"P(nu știe | corect) = {p_nu_stie_corect} = {float(p_nu_stie_corect):.4f}, simulat {sim[1]:.4f}")
# #endregion
