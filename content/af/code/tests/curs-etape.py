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

same('4 5 3 4\n3 1 100\n3 2 100\n1 2 1\n1 4 100\n2 4 100\n', 'flux 200 200 etape, lant lung: 200 etape, lant scurt: 2', 'cursul 7')
random.seed(1)
for _ in range(200):
    n, s, t, es = retea(nmax=5)
    text = f'{n} {len(es)} {s} {t}\n' + ''.join('%d %d %d\n' % e for e in es)
    o = run(text).split(); f = max_flow(graf(n, es), s, t)
    check(int(o[1]) == int(o[2]) == f and int(o[6]) <= f, 'valoare și număr de etape', text)
    check(int(o[-1]) == len(edmonds_karp(graf(n, es), s, t)[0]), 'etape Edmonds-Karp', text)
print('ok aleator')
