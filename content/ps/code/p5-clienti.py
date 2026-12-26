# #region solutie
from fractions import Fraction as F
import random

def momente(prob):
    """E[Y] și Var[Y] din funcția de masă, construită client cu client."""
    masa = {0: F(1)}
    for p in prob:
        noua = {}
        for y, q in masa.items():
            noua[y] = noua.get(y, 0) + q * (1 - p)        # clientul nu vine
            noua[y + 1] = noua.get(y + 1, 0) + q * p      # clientul vine
        masa = noua
    media = sum(y * q for y, q in masa.items())
    return media, sum(y * y * q for y, q in masa.items()) - media**2

random.seed(1)
n = 6
for _ in range(5):
    prob = [F(random.randint(0, 20), 20) for _ in range(n)]
    media, varianta = momente(prob)
    maxim = media - media**2 / n
    print(f"E[Y] = {media}, Var[Y] = {float(varianta):.4f} ≤ {float(maxim):.4f}",
          " formule:", media == sum(prob) and varianta == sum(p * (1 - p) for p in prob))
print("toți cu 1/3:", *momente([F(1, 3)] * n), "  maximul:", 2 - F(4, 6))
# #endregion
