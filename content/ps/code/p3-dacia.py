# #region solutie
from fractions import Fraction as F

uzine = {"Tanger": (F(7, 10), F(19, 100)),      # (ponderea uzinei, rata de probleme)
         "Mioveni": (F(2, 10), F(6, 100)),
         "Casablanca": (F(1, 10), F(19, 100))}

p_defect = sum(pondere * rata for pondere, rata in uzine.values())
dupa_defect = {nume: pondere * rata / p_defect for nume, (pondere, rata) in uzine.items()}

print("P(defect) =", p_defect, "=", float(p_defect))
for nume, p in dupa_defect.items():
    print(f"P({nume} | defect) = {p} = {float(p):.4f}")
# #endregion
