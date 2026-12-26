from harness import *
m = program()
# valoarea exactă: h(y) = P(faliment | averea y) verifică un sistem liniar pe averile întregi c..999
def exact(c, w=100, T=1000):
    n = T - c; A = np.eye(n); b = np.zeros(n)
    for i in range(n):
        for j in range(11):
            y = i + 2**j; q = (5 / 6)**j / 6          # averea după joc: (c+i) - c + 2^j
            if y < c: b[i] += q
            elif y < T: A[i, y - c] -= q
    return np.linalg.solve(A, b)[w - c]
for c, s in zip(m['preturi'], m['rezultate']):
    h = exact(c); aproape(f'faliment c={c}', s, h, 4.5 * sqrt(max(h * (1 - h), 1e-4) / 10_000))
    print('exact', c, round(h, 4))
d = m['joaca'](200_000)
for j in range(4):
    q = (5 / 6)**j / 6; aproape(f'P(X=2^{j})', np.mean(d == 2**j), q, 4.5 * sqrt(q / 200_000))
partiale = [sum((5 / 6)**(k - 1) / 6 * 2**(k - 1) for k in range(1, n + 1)) for n in (10, 40)]
aproape('suma partiala', partiale[1], ((5 / 3)**40 - 1) / 4, 1)
