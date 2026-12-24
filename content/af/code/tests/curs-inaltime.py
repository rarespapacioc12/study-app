from harness import *
from af import *

same('8 7\n1 2\n3 4\n5 6\n7 8\n2 4\n6 8\n4 8\n', '2 4 4 8 6 8 8 0 8 3 8')

random.seed(1)
for _ in range(200):
    n = random.randint(1, 16); un = [(random.randint(1, n), random.randint(1, n)) for _ in range(random.randint(0, 25))]
    t = f'{n} {len(un)}\n' + ''.join(f'{x} {y}\n' for x, y in un); L = run(t).split('\n'); tata = [0] + list(map(int, L[0].split()))
    def urca(u): return (u, 0) if tata[u] == 0 else (lambda r: (r[0], r[1] + 1))(urca(tata[u]))
    P = [urca(i) for i in range(1, n + 1)]
    for l in filter(None, L[1:]):
        r, h, nr = map(int, l.split()); ad = [d for q, d in P if q == r]
        check(max(ad) == h and len(ad) == nr and nr >= 2 ** h, 'înălțime', t)
print('ok aleator')
