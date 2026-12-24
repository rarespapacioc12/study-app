from harness import *
from af import *

def ref(n, es):
    """Costul minim, prin toate ordinile care încep cu 0."""
    w = {}
    for x, y, c in es: w[x, y] = min(c, w.get((x, y), inf))
    return min((sum(w.get(e, inf) for e in zip((0, *p), (*p, 0))) for p in permutations(range(1, n))), default=inf) if n > 1 else inf
def text(n, es): return f'{n} {len(es)}\n' + ''.join('%d %d %d\n' % e for e in es)
EX = [(0, 1, 3), (0, 2, 1), (0, 3, 6), (1, 2, 4), (1, 3, 2), (2, 3, 5)]; EX += [(y, x, c) for x, y, c in EX]
same(text(4, EX), '11 0 2 3 1 0')
same('3 2\n0 1 5\n1 2 5\n', 'Nu exista solutie', 'fără soluție')

random.seed(1)
for _ in range(200):
    n = random.randint(1, 7); es = [(x - 1, y - 1, c) for x, y, c in rand_graph(n, random.randint(0, 42), True, (0, 20))]
    if es and random.random() < .3: x, y, c = random.choice(es); es.append((x, y, random.randint(0, 20)))   # arc multiplu
    r = ref(n, es); out = run(text(n, es)).split('\n')
    if r == inf: check(out[0] == 'Nu exista solutie', 'fără soluție', text(n, es)); continue
    c = list(map(int, out[1].split())); w = {}
    for x, y, k in es: w[x, y] = min(k, w.get((x, y), inf))
    check(int(out[0]) == r == sum(w[e] for e in zip(c, c[1:])) and c[0] == c[-1] == 0 and sorted(c[1:]) == list(range(n)), f'cost {r}', text(n, es))
n = 17; run(text(n, [(x, y, (x * y * 7 + x) % 50) for x in range(n) for y in range(n) if x != y]))   # încape în timp
print('ok aleator')
