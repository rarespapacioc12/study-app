# #region solutie
from fractions import Fraction as F
from math import comb, sqrt
from scipy.stats import norm

# (a) S_100 = 2B - 100, cu B ~ Bin(100, 1/2);  |S_100| <= 20  <=>  40 <= B <= 60
exact = F(sum(comb(100, k) for k in range(40, 61)), 2 ** 100)
strict = F(sum(comb(100, k) for k in range(41, 60)), 2 ** 100)      # |S_100| < 20

# (b) TLC, fără și cu corecția de continuitate
sigma = sqrt(100)
tlc = 2 * norm.cdf(20 / sigma) - 1
corectat = 2 * norm.cdf(21 / sigma) - 1       # pozițiile sunt din 2 în 2: jumătate de pas = 1

print(f"exact:    P(|S| <= 20) = {float(exact):.4f}   P(|S| < 20) = {float(strict):.4f}")
print(f"TLC:      {tlc:.4f}")
print(f"corectat: {corectat:.4f}")
# #endregion
