# #region solutie
from scipy.stats import norm

def Phi(z): return norm.cdf(z)

mu, sigma = 900, 200
a = Phi((1200 - mu) / sigma) - Phi((600 - mu) / sigma)
b = Phi((640 - mu) / sigma)
c = mu + sigma * norm.ppf(0.03)
print(f"(a) {a:.4f}  (b) {b:.4f}  (c) {c:.2f} monede")

mu, sigma = -3, 2                       # N(-3, 4): 4 este varianța
d1 = Phi((1 - mu) / sigma)
d2 = Phi((-1 - mu) / sigma) + 1 - Phi((1 - mu) / sigma)
d3 = 2 * (1 - Phi(1 / sigma))
d4 = mu + sigma * norm.ppf(1 - 0.33)
print(f"(d) {d1:.4f}, {d2:.4f}, {d3:.4f}; valoarea depășită cu probabilitatea 0,33: {d4:.4f}")
# #endregion
