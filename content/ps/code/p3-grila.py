# #region solutie
from fractions import Fraction as F

p_stie = F(3, 4)
p_corect_stie, p_corect_ghicit = F(1), F(1, 5)

p_corect = p_stie * p_corect_stie + (1 - p_stie) * p_corect_ghicit     # probabilitate totală
p_stie_corect = p_stie * p_corect_stie / p_corect                      # Bayes

print("(a) P(corect) =", p_corect)
print("(b) P(știe | corect) =", p_stie_corect)
# #endregion
