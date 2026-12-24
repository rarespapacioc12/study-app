from harness import *
from af import *

def ref(n, es):
    """Costul minim, prin toate ordinile care încep cu 0."""
    w = {}
    for x, y, c in es: w[x, y] = min(c, w.get((x, y), inf))
    return min((sum(w.get(e, inf) for e in zip((0, *p), (*p, 0))) for p in permutations(range(1, n))), default=inf) if n > 1 else inf
def text(n, es): return f'{n} {len(es)}\n' + ''.join('%d %d %d\n' % e for e in es)
EX = [(0, 1, 3), (0, 2, 1), (0, 3, 6), (1, 2, 4), (1, 3, 2), (2, 3, 5)]; EX += [(y, x, c) for x, y, c in EX]
same(text(4, EX), 11)
same('3 2\n0 1 5\n1 2 5\n', 'Nu exista solutie', 'fără soluție')

random.seed(1)
for _ in range(150):
    n = random.randint(1, 7); es = [(x - 1, y - 1, c) for x, y, c in rand_graph(n, random.randint(0, 42), True, (0, 20))]
    r = ref(n, es); check(run(text(n, es)).strip() == ('Nu exista solutie' if r == inf else str(r)), f'cost {r}', text(n, es))
print('ok aleator')
