from harness import *
m = program()
# exact: u[k] = P(acasă la pasul 2k), apoi prima revenire g din u[k] = sum g[j] u[k-j]
K = 5000
c = np.ones(K + 1); b = np.ones(K + 1); b[1] = 1 / 3
for k in range(1, K + 1): c[k] = c[k - 1] * (2 * k - 1) / (2 * k)                    # C(2k,k)/4^k
for k in range(1, K): b[k + 1] = ((10 * k * k + 10 * k + 3) * b[k] - k * k * b[k - 1]) / (9 * (k + 1)**2)
def revenire(u):
    g = np.zeros(K + 1)
    for k in range(1, K + 1): g[k] = u[k] - g[1:k] @ u[k - 1:0:-1]
    return np.cumsum(g)[[50, 500, 5000]]
ex = {1: revenire(c), 2: revenire(c * c), 3: revenire(c * b)}
print('exact', {d: v.round(4).tolist() for d, v in ex.items()})
aproape('1D, formula', ex[1][0], 1 - comb(100, 50) / 2**100, 1e-12)
# u pentru primii pași, prin enumerare
for d, u in ((2, c * c), (3, c * b)):
    pas = {tuple(s * (i == j) for j in range(d)): F(1, 2 * d) for i in range(d) for s in (1, -1)}
    q = {(0,) * d: F(1)}
    for t in range(1, 7):
        n = {}
        for p, a in q.items():
            for w, pr in pas.items(): k = tuple(map(sum, zip(p, w))); n[k] = n.get(k, 0) + a * pr
        q = n
        if t % 2 == 0: aproape(f'u, d={d}, t={t}', q[(0,) * d], u[t // 2], 1e-12)
for d in ex: ok(f'simularea, d={d}', all(abs(a - p) <= 4 * sqrt(p * (1 - p) / 2000) for a, p in zip(m['rezultate'][d], ex[d])))
