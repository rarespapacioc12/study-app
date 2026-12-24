from harness import *
from af import *

def rand_dag(n, m):
    lab = list(range(1, n + 1)); random.shuffle(lab)
    return [(lab[x - 1], lab[y - 1], random.randint(-5, 9)) for x, y in rand_graph(n, m)]
def txt(n, es): return ' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}>{y}:{c}' for x, y, c in es)

same('6 8 3 2\n3 5 4\n3 2 8\n1 5 1\n1 6 2\n6 2 1\n5 4 2\n5 2 7\n4 2 1\n', '''1 3 6 5 4 2
inf/0 inf/0 0/0 inf/0 inf/0 inf/0
inf/0 8/3 0/0 inf/0 4/3 inf/0
inf/0 8/3 0/0 inf/0 4/3 inf/0
inf/0 8/3 0/0 6/5 4/3 inf/0
inf/0 7/4 0/0 6/5 4/3 inf/0
inf/0 7/4 0/0 6/5 4/3 inf/0
3 5 4 2''')

random.seed(1)
for _ in range(200):
    n = random.randint(1, 7); es = rand_dag(n, random.randint(0, 12)); s, t = random.randint(1, n), random.randint(1, n)
    text = f'{n} {len(es)} {s} {t}\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es)
    H = G(txt(n, es), True); d = dist(H, s)
    ls = [l.split() for l in run(text).strip().split('\n')]
    check(is_topo(H, [int(x) for x in ls[0]]), 'sortare', text)
    check([x.split('/')[0] for x in ls[n]] == [str(d[v]) for v in H.V], 'distanțe', text)
    if d[t] < inf: p = [int(x) for x in ls[n + 1]]; check(p[0] == s and p[-1] == t and cost(H, p) == d[t], 'drum', text)
    else: check(ls[n + 1][0] == 'nu', 'fără drum', text)
print('ok aleator')
