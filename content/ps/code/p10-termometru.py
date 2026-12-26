# #region solutie
import numpy as np

mu, tau, sigma = 21.0, 0.5, 1.0
np.random.seed(1)
N = 20_000                      # termometre (fiecare cu eroarea lui de calibrare)

def eroare(abatere, forma):
    """Eroare uniformă, cu media 0 și abaterea standard dată."""
    return abatere * np.sqrt(12) * (np.random.random(forma) - 0.5)

print("  n   Var simulată   tau² + sigma²/n")
for n in (1, 10, 100, 400):
    Z = eroare(tau, (N, 1))     # aceeași la toate măsurătorile unui termometru
    X = mu + Z + eroare(sigma, (N, n))
    medii = X.mean(axis=1)
    print(f"{n:4}   {medii.var():.4f}         {tau**2 + sigma**2 / n:.4f}")

print("Cov(X1, X2) ≈", round(np.cov(X[:, 0], X[:, 1])[0, 1], 3), " tau² =", tau ** 2)
print("P(|media - mu| >= 0,5) ≈", np.mean(abs(medii - mu) >= 0.5), "cu 400 de măsurători")
# #endregion
