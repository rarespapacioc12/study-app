# #region solutie
import numpy as np
import matplotlib.pyplot as plt

CASTIG = np.array([1, 2, 6, 22, 200, 1_000_000])
W = 100_000

def bev(valori):                      # media geometrică, valori egal probabile
    return np.exp(np.mean(np.log(valori)))

def faliment(c, w=W, tinta=1_000_000, simulari=10_000):
    avere = np.full(simulari, float(w))
    activi = np.arange(simulari)
    while activi.size:
        zar = (6 * np.random.random(activi.size)).astype(int)
        avere[activi] += CASTIG[zar] - c
        a = avere[activi]
        activi = activi[(a >= c) & (a < tinta)]
    return np.mean(avere < c)

def bisectie(f, a, b, eps=1e-12):     # f descrescătoare, f(a) > 0 > f(b)
    while b - a > eps:
        mijloc = (a + b) / 2
        if f(mijloc) > 0:
            a = mijloc
        else:
            b = mijloc
    return (a + b) / 2

np.random.seed(1)
print(f"E[X] = {CASTIG.mean():.2f},  BEV[X] = {bev(CASTIG):.2f}")
scump = faliment(50_000)
ieftin = faliment(bev(CASTIG))
print("(a) faliment la prețul 50 000:", scump, "  la prețul BEV[X]:", ieftin)

def f(alfa):
    return bev((1 - alfa) * W + CASTIG) - W

alfa = bisectie(f, 0, 1)
print(f"(b) alfa = {alfa:.4f}, adică cel mult {alfa * W:.0f} de ruble")

t = np.linspace(0, 1, 200)
plt.plot(t, [f(a) for a in t])
plt.axhline(0, color="gray")
plt.axvline(alfa, color="red", linestyle="--")
plt.xlabel("α")
plt.ylabel("BEV[(1-α)w + X] - w")
plt.show()
# #endregion
