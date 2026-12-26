# #region solutie
from fractions import Fraction as F

p_disc, p_backup = F(5, 100), F(1, 100)

pierdere = p_disc * p_backup * p_backup      # toate trei se defectează
pastrare = 1 - pierdere

print("P(se pierde)  =", pierdere, "=", float(pierdere))
print("P(se păstrează) =", pastrare, "=", float(pastrare))
# #endregion
