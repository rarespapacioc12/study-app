from harness import *
from af import *

def minim(es):
    """Forță brută: cel mai mic număr de lanțuri simple care partiționează muchiile."""
    m = len(es); full = (1 << m) - 1; lant = set()
    st = {(0, v) for e in es for v in e}
    while st:
        nou = set()
        for mask, v in st:
            for i, e in enumerate(es):
                if not mask >> i & 1 and v in e: nou.add((mask | 1 << i, e[0] + e[1] - v))
        lant |= {a for a, _ in nou}; st = nou
    best = [0] + [99] * full
    for mask in range(1, full + 1):
        sub = mask
        while sub:
            if sub in lant: best[mask] = min(best[mask], best[mask ^ sub] + 1)
            sub = (sub - 1) & mask
    return best[full]

def verifica(n, es, k=None):
    text = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    r = [list(map(int, l.split())) for l in run(text).splitlines()]
    k = minim(es) if k is None else k
    check(r[0] == [k] and len(r) == k + 1 and all(len(d) > 1 for d in r[1:]), f'trebuia {k}', text)
    check(Counter(tuple(sorted(e)) for d in r[1:] for e in zip(d, d[1:])) == Counter(tuple(sorted(e)) for e in es), 'muchii', text)
    return r

a = [(1, 2), (2, 3), (3, 4), (4, 5), (1, 5), (2, 5), (1, 4)]    # slide-ul 50
print('slide 50:', verifica(5, a))
print('plicul:', verifica(5, a + [(2, 4)]))                      # slide-ul 9, a doua diagramă
print('ciclu:', verifica(6, a + [(2, 4), (1, 6), (5, 6)], 1))    # slide-ul 9, prima diagramă
print('poduri:', verifica(4, [(1, 2), (1, 2), (1, 3), (1, 3), (1, 4), (2, 4), (3, 4)]))
random.seed(1)
for _ in range(150):
    n = random.randint(2, 6)
    es = rand_graph(n, random.randint(1, 8), connected=True)[:8]
    if len(components(' '.join(f'{x}-{y}' for x, y in es))) > 1: continue
    if random.random() < .3 and len(es) < 8: es.append(random.choice(es))
    verifica(n, es)
print('ok aleator')
