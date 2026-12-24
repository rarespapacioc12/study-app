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

same('4 5\n1 2 3\n1 3 5\n2 4 6\n3 4 4\n3 2 3\n', '8')
same('1 0\n', '0', 'un singur vârf')
same('1 1\n1 1 5\n', '0', 'buclă')
same('3 1\n1 2 4\n', '0', 't inaccesibil')
k = 100000
same(f'2 {k}\n' + '1 2 100000\n' * k, str(k * 100000), 'depășire de int')
random.seed(1)
for _ in range(300):
    n, _, _, es = retea(True)
    if random.random() < .3: v = random.randint(1, n); es.append((v, v, 3))
    text = f'{n} {len(es)}\n' + ''.join('%d %d %d\n' % e for e in es)
    check(int(run(text)) == max_flow(graf(n, es), 1, n), 'valoare', text)
print('ok aleator')
