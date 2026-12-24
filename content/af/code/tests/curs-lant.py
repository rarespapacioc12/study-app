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

same('6 7\n5 1 6 6\n5 3 8 2\n1 4 3 3\n1 2 5 3\n3 4 4 2\n2 6 7 3\n4 6 5 5\n6\n5 3 4 1 2 6\n',
     '6 2 3 2 4 i(P) = 2 5 1 6/6 5 3 4/8 1 4 1/3 1 2 5/5 3 4 4/4 2 6 5/7 4 6 5/5', 'cursul 7')
random.seed(1); facute = 0
while facute < 150:
    n, s, t, es = retea(); es = [e for e in es if e[1] != s and e[0] != t]
    if not es: continue
    # un flux parțial: o parte din pașii Edmonds-Karp
    H = graf(n, es); pasi, _ = edmonds_karp(H, s, t); f = {e[:2]: 0 for e in es}
    for d, k in pasi[:random.randint(0, len(pasi))]:
        for x, y in zip(d, d[1:]):
            if (x, y) in f: f[x, y] += k
            else: f[y, x] -= k
    L = simple_paths(G(' '.join(f'{x}-{y}' for x, y, _ in es) + f' {s} {t}', False), s, t)
    if not L: continue
    P = random.choice(L); facute += 1; cap = {e[:2]: e[2] for e in es}
    text = f'{n} {len(es)}\n' + ''.join('%d %d %d %d\n' % (*e, f[e[:2]]) for e in es) + f'{len(P)}\n' + ' '.join(map(str, P)) + '\n'
    o = run(text).split('\n'); rez = [cap[e] - f[e] if e in cap else f[e[::-1]] for e in zip(P, P[1:])]
    check(list(map(int, o[0].split())) == rez and o[1] == f'i(P) = {min(rez)}', 'capacități reziduale', text)
    nou = [int(l.split()[2].split('/')[0]) for l in o[2:] if l]; vechi = [f[e[:2]] for e in es]
    # proprietatea din curs: f_P este flux și val(f_P) = val(f) + i(P)
    check(e_flux(n, s, t, es, nou) == e_flux(n, s, t, es, vechi) + min(rez), 'flux revizuit', text)
print('ok aleator')
