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

same('6 7 5 6\n5 1 6 6\n5 3 8 4\n1 4 3 1\n1 2 5 5\n3 4 4 4\n2 6 7 5\n4 6 5 5\n', 'val(f) = 10', 'cursul 7')
same('3 2 1 3\n1 2 5 2\n2 3 5 1\n', 'nu este flux', 'fără conservare')
same('3 2 1 3\n1 2 1 2\n2 3 5 2\n', 'nu este flux', 'peste capacitate')
random.seed(1); bune = 0
for _ in range(400):
    n, s, t, es = retea(nmax=4, cmax=3); es = [e for e in es if e[1] != s and e[0] != t]
    if random.random() < .5: f = [random.randint(0, c + (random.random() < .2)) for *_, c in es]
    else:
        q = edmonds_karp(graf(n, es), s, t)[1] if es else {}; f = [q[x, y] for x, y, _ in es]
    v = e_flux(n, s, t, es, f); bune += v is not None
    same_ = 'nu este flux' if v is None else f'val(f) = {v}'
    text = f'{n} {len(es)} {s} {t}\n' + ''.join('%d %d %d %d\n' % (*e, g_) for e, g_ in zip(es, f))
    check(run(text).strip() == same_, 'verificare', text)
check(50 < bune < 390, 'ambele cazuri')
print('ok aleator')
