from harness import *
from af import *

same('1 3\n7 8 6\n1 2 9\n4 5 3\n', 3)
same('1 3\n1 5 3\n4 8 6\n7 2 9\n', 1, 'doar coloana 2 rotită')
same('1 1\n1\n', 0, 'n = 1')

def moves(t, n):
    for i in range(n):
        for d in (1, n - 1):
            r = list(t); r[i*n:i*n+n] = t[i*n+d:i*n+n] + t[i*n:i*n+d]; yield tuple(r)
            c = list(t)
            for k in range(n): c[k*n+i] = t[((k + d) % n)*n+i]
            yield tuple(c)
def dist_all(n, depth):
    """Numărul minim de mutări, cu linii și coloane amestecate, prin BFS pe configurații."""
    s = tuple(range(1, n*n + 1)); D = {s: 0}; q = deque([s])
    while q:
        u = q.popleft()
        if D[u] < depth:
            for v in moves(u, n):
                if v not in D: D[v] = D[u] + 1; q.append(v)
    return D
D = {1: {(1,): 0}, 2: dist_all(2, 9), 3: dist_all(3, 3), 4: dist_all(4, 4)}

random.seed(1)
for _ in range(200):
    n = random.randint(1, 5); rows = [[i*n + j + 1 for j in range(n)] for i in range(n)]
    ks = [random.randrange(n) if random.random() < .7 else 0 for _ in range(n)]
    rows = [r[k:] + r[:k] for r, k in zip(rows, ks)]
    if random.random() < .5:
        rows = [[(x - 1) % n * n + (x - 1) // n + 1 for x in r] for r in rows]; rows = [list(c) for c in zip(*rows)]
    flat = tuple(x for r in rows for x in r); text = f'1 {n}\n' + '\n'.join(' '.join(map(str, r)) for r in rows) + '\n'
    got = int(run(text)); want = sum(min(k, n - k) for k in ks)
    check(got == want, f'așteptat {want}, obținut {got}', text)
    if n in D and (flat in D[n] or n <= 3): check(D[n][flat] == got, 'minim real', text)
print('ok aleator')
