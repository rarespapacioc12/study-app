# #region solutie
from fractions import Fraction as F

N = 100

# numărare directă
favorabile = [n for n in range(1, N + 1) if n % 2 == 0 or n % 3 == 0 or n % 5 == 0]

# includere și excludere: în {1, ..., N} sunt N // d multipli ai lui d
multipli = {d: N // d for d in (2, 3, 5, 6, 10, 15, 30)}
prin_formula = (multipli[2] + multipli[3] + multipli[5]
                - multipli[6] - multipli[10] - multipli[15] + multipli[30])

print(multipli)
print("favorabile:", len(favorabile), " prin formulă:", prin_formula, " probabilitate:", F(prin_formula, N))
# #endregion
