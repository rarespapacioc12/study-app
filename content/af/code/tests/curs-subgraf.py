from harness import *
from af import *

A = '6 7\n1 2 3 4 5 6\n1 2\n1 3\n2 3\n2 4\n2 6\n1 5\n5 6\n'
same(A + '6 6\n1 2 3 4 5 6\n1 2\n1 3\n2 3\n2 6\n1 5\n5 6\n', 'subgraf DA partial DA indus NU', 'fără muchia 2-4')
same(A + '4 3\n1 2 5 6\n1 2\n2 6\n1 5\n', 'subgraf DA partial NU indus NU', 'fără 5-6')
same(A + '4 4\n1 2 5 6\n1 2\n2 6\n1 5\n5 6\n', 'subgraf DA partial NU indus DA', 'indus')

random.seed(1)
for _ in range(150):
    n = random.randint(1, 5); es = rand_graph(n, random.randint(0, 8)); V1 = random.sample(range(1, n + 2), random.randint(1, n))
    if random.random() < .3: V1 = [*range(1, n + 1)]
    ind = [e for e in es if set(e) <= set(V1)]; prs = [(x, y) for x in V1 for y in V1 if x < y]
    E1 = ind if random.random() < .4 else random.sample(ind, random.randint(0, len(ind))) if random.random() < .7 else random.sample(prs, random.randint(0, len(prs)))
    fmt = lambda V, E: f'{len(V)} {len(E)}\n{" ".join(map(str, V))}\n' + ''.join(f'{y} {x}\n' for x, y in E)
    text = fmt([*range(1, n + 1)], es) + fmt(V1, E1)
    s = max(V1) <= n and all(e in es for e in E1); p = s and len(V1) == n
    i = s and all((e in E1) for e in ind)
    check(run(text).split()[1::2] == ['DA' if x else 'NU' for x in (s, p, i)], 'tip de subgraf', text)
print('ok aleator')
