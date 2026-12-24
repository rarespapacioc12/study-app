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

same('8 10 7 8\n7 1 10\n7 4 3\n1 2 3\n4 6 7\n6 1 9\n2 5 2\n2 3 5\n6 3 5\n5 8 8\n3 8 4\n',
     '3: 7 1 2 3 8 1: 7 4 6 3 8 2: 7 4 6 3 2 5 8 flux 6 7 1 3 7 4 3 1 2 3 4 6 3 6 1 0 2 5 2 2 3 1 6 3 3 5 8 2 3 8 4 taietura 1 7', 'cursul 8.1, varianta 1')

random.seed(1)
for i in range(300):
    n, s, t, es = retea(False)
    text = f'{n} {len(es)} {s} {t}\n' + ''.join('%d %d %d\n' % e for e in es)
    L = run(text).strip().split('\n'); k = next(j for j, l in enumerate(L) if l.startswith('flux'))
    val = int(L[k].split()[1]); f = [int(l.split()[2]) for l in L[k + 1:k + 1 + len(es)]]; X = set(map(int, L[-1].split()[1:]))
    H = graf(n, es)
    check(val == max_flow(H, s, t) == e_flux(n, s, t, es, f), 'flux maxim', text)
    check(s in X and t not in X and cut_capacity(H, X) == val, 'tăietură minimă', text)

    dr = [(int(l.split(':')[0]), list(map(int, l.split(':')[1].split()))) for l in L[:k]]
    check(sum(d for d, _ in dr) == val and all(len(a) <= len(b) for (_, a), (_, b) in zip(dr, dr[1:])), 'lungimi crescătoare', text)
print('ok aleator')
