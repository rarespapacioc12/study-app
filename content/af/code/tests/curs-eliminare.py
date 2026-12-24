from harness import *
from af import *
def text(n, es, *extra):
    return ' '.join(map(str, [n, len(es), *extra])) + '\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es)
def G_(n, es): return ' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}-{y}:{c}' for x, y, c in es)
G6 = [(4,6,2),(2,4,3),(2,6,5),(3,5,8),(3,6,9),(2,5,10),(1,3,11),(1,2,15),(5,6,20)]

same(text(3, [(1,2,1),(2,3,2),(1,3,3)]), '5 3')
g0 = G(G_(6, G6), False)
same(text(6, G6), f'{max(sum(c for *_, c in t) for t in spanning_trees(g0))} 33', 'graful din curs')

random.seed(1)
for _ in range(150):
    n = random.randint(1, 6)
    es = rand_graph(n, random.randint(0, 9), weights=(-5, 9), connected=True)
    t = text(n, es); w = [sum(c for *_, c in a) for a in spanning_trees(G(G_(n, es), False))]
    check(run(t).split() == [str(max(w)), str(min(w))], 'primul dă maximul, al doilea minimul', t)
print('ok aleator')
