# #region solutie
from fractions import Fraction as F

fete = range(1, 7)
media = sum(F(1, 6) * x for x in fete)
media_inversului = sum(F(1, 6) * F(1, x) for x in fete)     # formula de transport
inversul_mediei = 1 / media

print("E[1/X] =", media_inversului, "≈", round(float(media_inversului), 4))
print("1/E[X] =", inversul_mediei, "≈", round(float(inversul_mediei), 4))
# #endregion
