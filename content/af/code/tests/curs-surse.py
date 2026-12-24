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

same('5 5 2 2\n1 2\n4 5\n1 3 4\n2 3 5\n3 4 6\n3 5 2\n2 5 1\n', '9', 'două surse, două destinații')
random.seed(1)
for _ in range(200):
    n, _, _, es = retea(True); n = max(n, 3); v = random.sample(range(1, n + 1), n); a = random.randint(1, n - 1); b = random.randint(1, n - a)
    S, D = v[:a], v[a:a + b]; rest = v[a + b:]
    text = f'{n} {len(es)} {a} {b}\n' + ' '.join(map(str, S)) + '\n' + ' '.join(map(str, D)) + '\n' + ''.join('%d %d %d\n' % e for e in es)
    # tăietura minimă care separă toate sursele de toate destinațiile
    H = graf(n, es); best = min(cut_capacity(H, {*S, *m}) for k in range(len(rest) + 1) for m in combinations(rest, k))
    check(int(run(text)) == best, 'valoare', text)
print('ok aleator')
