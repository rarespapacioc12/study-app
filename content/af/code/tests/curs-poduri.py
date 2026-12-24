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

same('6 7 5 6\n5 1 6\n5 3 8\n1 4 3\n1 2 5\n3 4 4\n2 6 7\n4 6 5\n', '10 5 1 3 4', 'cursul 7')
random.seed(1)
for _ in range(250):
    n, s, t, es = retea()
    text = f'{n} {len(es)} {s} {t}\n' + ''.join('%d %d %d\n' % e for e in es)
    o = list(map(int, run(text).split())); poduri = set(zip(o[1::2], o[2::2])); cost_ = {(x, y): c for x, y, c in es}
    rest = lambda S: graf(n, [e for e in es if e[:2] not in S])
    check(t not in reach(rest(poduri), s) and sum(cost_[p] for p in poduri) == o[0], 'separă', text)
    # forță brută: orice submulțime de poduri
    if len(es) <= 7: check(o[0] == min(sum(cost_[p] for p in S) for k in range(len(es) + 1) for S in combinations(cost_, k) if t not in reach(rest(set(S)), s)), 'cost minim', text)
print('ok aleator')
