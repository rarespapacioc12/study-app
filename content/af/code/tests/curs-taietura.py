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

same('6 9\n5 1 6\n5 3 8\n1 3 2\n1 2 5\n1 4 3\n2 3 9\n3 4 4\n2 6 4\n4 6 5\n3\n5 1 3\n', 'c(K) = 12 directe: 1-2 1-4 3-4 inverse: 2-3', 'cursul 7')
random.seed(1)
for _ in range(150):
    n, s, t, es = retea(True); X = {s} | {v for v in range(1, n + 1) if v != t and random.random() < .5}
    text = f'{n} {len(es)}\n' + ''.join('%d %d %d\n' % e for e in es) + f'{len(X)}\n' + ' '.join(map(str, X)) + '\n'
    o = run(text).split('\n')
    check(o[0] == f'c(K) = {cut_capacity(graf(n, es), X)}', 'capacitate', text)
    check(o[1].split()[1:] == [f'{x}-{y}' for x, y, _ in es if x in X and y not in X] and o[2].split()[1:] == [f'{x}-{y}' for x, y, _ in es if x not in X and y in X], 'arce', text)
print('ok aleator')
