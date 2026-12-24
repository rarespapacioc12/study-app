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

same('6 8 1 6\n1 2 2 0\n1 3 1 0\n2 4 1 1\n2 5 2 4\n3 4 1 2\n3 5 1 9\n4 6 1 0\n5 6 2 0\n',
     'p: 0 0 0 0 0 0 1 x 1: 1 2 4 6 p: 0 0 0 1 4 1 1 x 4: 1 2 5 6 p: 0 0 0 2 4 4 1 x 5: 1 3 4 2 5 6 p: 0 1 0 2 5 5 F = 3, C = 10', 'cazul I, exemplul final')
same('4 5 1 4\n1 2 2 1\n1 3 1 3\n2 3 1 1\n2 4 2 4\n3 4 1 1\n',
     'p: 0 0 0 0 1 x 3: 1 2 3 4 p: 0 1 2 3 1 x 5: 1 2 4 p: 0 1 3 5 1 x 6: 1 3 2 4 p: 0 2 3 6 F = 3, C = 14', 'cazul I, rețeaua de la Bellman-Ford')
same('4 5 1 4\n1 2 1 5\n1 3 1 4\n2 3 1 -3\n3 2 1 4\n3 4 2 2\n',
     'p: 0 0 -3 -1 1 x 4: 1 2 3 4 p: 0 5 2 4 1 x 6: 1 3 4 p: 0 7 4 6 F = 2, C = 10', 'cazul II')
random.seed(1)
for i in range(150):
    n, s, t, es = retea(-3 if i % 2 else 0); text = scrie(n, s, t, es)
    F, C = brut(n, s, t, es); check(run(text).strip().split('\n')[-1] == f'F = {F}, C = {C}', 'flux și cost', text)
print('ok aleator')
