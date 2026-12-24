from harness import *
from af import *

def retea(parale=False, cmax=6, nmax=6):
    """Rețea aleatoare: n, s, t, arce (x, y, c); fără arce opuse sau paralele dacă parale=False."""
    n = random.randint(2, nmax); s, t = random.sample(range(1, n + 1), 2); es = []
    for _ in range(random.randint(0, 11)):
        x, y = random.sample(range(1, n + 1), 2)
        if parale or not any({x, y} == {a, b} for a, b, _ in es): es.append((x, y, random.randint(0 if parale else 1, cmax)))
    return n, s, t, es
def graf(n, es): return G(' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}>{y}:{c}' for x, y, c in es), True)
def e_flux(n, s, t, es, f):
    net = [0] * (n + 1)
    for (x, y, c), g_ in zip(es, f):
        if not 0 <= g_ <= c: return None
        net[x] += g_; net[y] -= g_
    return net[s] if all(net[v] == 0 for v in range(1, n + 1) if v not in (s, t)) else None

same('9 11 1 3\n1 8 5\n1 9 9\n3 5 7\n3 7 4\n4 3 5\n5 7 5\n6 2 2\n6 3 9\n8 4 8\n8 6 7\n9 4 7\n',
     '5: 1 8 4 3 5: 1 9 4 8 6 3 flux 10 1 8 5 1 9 5 3 5 0 3 7 0 4 3 5 5 7 0 6 2 0 6 3 5 8 4 0 8 6 5 9 4 5 taietura 1 4 9', 'tema')
same('6 8 5 6\n5 1 7\n5 3 8\n1 4 5\n1 3 2\n1 2 3\n3 2 4\n4 6 7\n2 6 5\n',
     '3: 5 1 2 6 4: 5 1 4 6 2: 5 3 2 6 1: 5 3 2 1 4 6 flux 10 5 1 7 5 3 3 1 4 5 1 3 0 1 2 2 3 2 3 4 6 5 2 6 5 taietura 1 2 3 5', 'cursul 8.1, varianta 2')

random.seed(1)
for i in range(300):
    n, s, t, es = retea(i % 2)
    text = f'{n} {len(es)} {s} {t}\n' + ''.join('%d %d %d\n' % e for e in es)
    L = run(text).strip().split('\n'); k = next(j for j, l in enumerate(L) if l.startswith('flux'))
    val = int(L[k].split()[1]); f = [int(l.split()[2]) for l in L[k + 1:k + 1 + len(es)]]; X = set(map(int, L[-1].split()[1:]))
    H = graf(n, es)
    check(val == max_flow(H, s, t) == e_flux(n, s, t, es, f), 'flux maxim', text)
    check(s in X and t not in X and cut_capacity(H, X) == val, 'tăietură minimă', text)
    ok = i % 2 == 0
    dr = [(int(l.split(':')[0]), list(map(int, l.split(':')[1].split()))) for l in L[:k]]
    check(sum(d for d, _ in dr) == val and all(len(a) <= len(b) for (_, a), (_, b) in zip(dr, dr[1:])), 'lungimi crescătoare', text)

    if ok: check([(p, d) for d, p in dr] == edmonds_karp(H, s, t)[0], 'aceleași drumuri', text)
print('ok aleator')
