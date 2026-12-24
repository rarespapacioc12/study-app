from harness import *
from af import *

same('6 7\n1 2\n1 5\n2 3\n2 4\n2 6\n3 4\n3 5\n', 'arbore 1 2 arbore 2 3 arbore 3 4 inapoi 4 2 arbore 3 5 inapoi 5 1 arbore 2 6 ciclu 4 3 2 4', 'graful din curs')

random.seed(1)
for _ in range(200):
    n = random.randint(1, 8); es = rand_graph(n, random.randint(0, 10)); text = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    l = [r.split() for r in run(text).strip().split('\n')]; E = {frozenset(e) for e in es}
    tree = {int(r[2]): int(r[1]) for r in l if r[0] == 'arbore'}; back = [(int(r[1]), int(r[2])) for r in l if r[0] == 'inapoi']
    c = len(components(' '.join([*map(str, range(1, n + 1)), *(f'{x}-{y}' for x, y in es)])))
    check(len(tree) == n - c and {frozenset(e) for e in [*tree.items(), *back]} == E and len(tree) + len(back) == len(es), 'fiecare muchie o dată', text)
    def anc(v): return [v] + (anc(tree[v]) if v in tree else [])
    check(all(v in anc(u) for u, v in back), 'înapoi = spre un strămoș', text)
    if len(es) == n - c: check(l[-1] == ['fara', 'ciclu'], 'aciclic', text)
    else:
        k = [*map(int, l[-1][1:])]; check(l[-1][0] == 'ciclu' and k[0] == k[-1] and len(set(k)) == len(k) - 1 >= 3 and all(frozenset(e) in E for e in zip(k, k[1:])), 'ciclu', text)
print('ok aleator')
