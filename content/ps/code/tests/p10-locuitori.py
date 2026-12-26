from harness import *
m = program()
ok('n', (m['n0'], m['n_finit'](50_000), m['n_finit'](2_100_000), m['n_finit'](10**9)) == (12500, 10001, 12427, 12500))
ok('orașul mic', m['cov'] == F(-2, 45) and m['var'] == F(2, 45))
# formulele, pentru toate orașele cu N <= 6; hipergeometrica
for N in range(2, 7):
    for K in range(N + 1):
        q = F(K, N)
        for n in range(1, N + 1):
            d = {F(k, n): F(comb(K, k) * comb(N - K, n - k), comb(N, n)) for k in range(n + 1)}
            if E(d) != q or Var(d) != q * (1 - q) / n * F(N - n, N - 1): ok(f'{N} {K} {n}', False)
ok('toate orașele mici', True)
# n este cel mai mic care satisface condiția
def bun(N, n): return F(1, 4 * n) * F(N - n, N - 1) / F(4, 10000) <= F(1, 20)
ok('minim', all(bun(N, m['n_finit'](N)) and not bun(N, m['n_finit'](N) - 1) for N in (50_000, 2_100_000)))
