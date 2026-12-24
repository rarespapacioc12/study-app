from harness import *
from af import *

def brut(n, s, t, es):
    """(flux maxim, cost minim), încercând toate fluxurile întregi; es = (x, y, capacitate, cost)."""
    best = (0, 0)
    for f in product(*(range(c + 1) for _, _, c, _ in es)):
        net = [0] * (n + 1)
        for (x, y, _, _), k in zip(es, f): net[x] += k; net[y] -= k
        if all(net[v] == 0 for v in range(1, n + 1) if v not in (s, t)): best = min(best, (-net[s], sum(k * e[3] for k, e in zip(f, es))))
    return -best[0], best[1]
def retea(cost_min, ciclu_neg=False):
    while True:
        n = random.randint(2, 5); s, t = random.sample(range(1, n + 1), 2)
        es = [(*random.sample(range(1, n + 1), 2), random.randint(1, 2), random.randint(cost_min, 6)) for _ in range(random.randint(1, 7))]
        if negative_cycle(G(' '.join(f'{x}>{y}:{c}' for x, y, _, c in es), True)) == ciclu_neg: return n, s, t, es
def scrie(n, s, t, es): return f'{n} {len(es)} {s} {t}\n' + ''.join('%d %d %d %d\n' % e for e in es)

same('5 5 1 5\n1 2 3 2\n2 5 3 3\n2 3 2 -5\n3 4 2 1\n4 2 2 1\n', 'faza 1: F = 3, C = 15 faza 2: F = 3, C = 9', 'exemplul din PDF')
random.seed(1)
for i in range(150):
    n, s, t, es = retea(-6, i % 3 > 0); text = scrie(n, s, t, es)
    F, C = brut(n, s, t, es); check(run(text).strip().split('\n')[-1] == f'faza 2: F = {F}, C = {C}', 'flux și cost', text)
print('ok aleator')
