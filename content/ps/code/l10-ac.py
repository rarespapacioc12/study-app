# #region solutie
import numpy as np
import matplotlib.pyplot as plt

T, L = 2.0, 1.0                    # distanța dintre linii, lungimea acului (L <= T)
N = 1_000_000
np.random.seed(1)

# (a)
p_exact = 2 * L / (np.pi * T)

# (b) y = înălțimea centrului față de linia de sub el; theta = unghiul cu liniile
def directie_cu_pi(n):
    theta = np.pi * np.random.random(n)
    return np.cos(theta), np.sin(theta)

# (d) direcția fără pi: un punct uniform în semidisc, adus la distanța 1 de origine
def directie_fara_pi(n):
    a = 2 * np.random.random(2 * n + 100) - 1
    b = np.random.random(2 * n + 100)
    r2 = a ** 2 + b ** 2
    bun = (r2 <= 1) & (r2 > 0)
    r = np.sqrt(r2[bun][:n])
    return a[bun][:n] / r, b[bun][:n] / r

def arunca(directie, n):
    y = T * np.random.random(n)
    c, s = directie(n)
    atinge = (y - L / 2 * s <= 0) | (y + L / 2 * s >= T)
    return y, c, s, atinge

n = np.arange(1, N + 1)
y, c, s, atinge = arunca(directie_cu_pi, N)
frecventa = np.cumsum(atinge) / n
print(f"(a) p = {p_exact:.5f}   (b) frecvența: {frecventa[-1]:.5f}")

# (c) p = 2L / (pi T), deci pi = 2L / (p T)
pi_c = 2 * L / (T * frecventa[-1])
atinge_d = arunca(directie_fara_pi, N)[3]
pi_d = 2 * L / (T * atinge_d.mean())
print(f"(c) pi ≈ {pi_c:.4f}   (d) fără pi: {pi_d:.4f}")

# desen: primele 100 de ace, puse la întâmplare pe o foaie cu 5 linii
k = 100
x0 = 12 * np.random.random(k)
y0 = y[:k] + T * np.floor(4 * np.random.random(k))
plt.figure(figsize=(9, 5))
for i in range(5):
    plt.axhline(i * T, color="gray", linewidth=1)
for i in range(k):
    dx, dy = L / 2 * c[i], L / 2 * s[i]
    plt.plot([x0[i] - dx, x0[i] + dx], [y0[i] - dy, y0[i] + dy],
             color="red" if atinge[i] else "steelblue")
plt.gca().set_aspect("equal")
plt.title("Primele 100 de ace (roșu: intersectează o linie)")

plt.figure(figsize=(9, 4))
plt.plot(n[::100], frecventa[::100], label="frecvența relativă")
plt.axhline(p_exact, color="red", linestyle="--", label="p exact")
plt.xscale("log")
plt.xlabel("N")
plt.legend()
plt.show()
# #endregion
