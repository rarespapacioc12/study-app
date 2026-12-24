from harness import *
from af import *

same('2\n5 6 1\n0 1 7 3 6\n1 2 1\n1 3 7\n1 4 3\n3 4 4\n2 5 5\n4 5 6\n4 4 2\n1 0 2 3\n1 2 1\n2 3 1\n2 4 1\n3 4 1\n', 'DA NU')

random.seed(1)
text, exp = '', []
for _ in range(400):
    n = random.randint(1, 6); st = random.randint(1, n)
    es = rand_graph(n, random.randint(0, 10), weights=(1, 9), connected=True)
    s = G(' '.join([str(v) for v in range(1, n + 1)] + ['%d-%d:%d' % e for e in es]), False)
    d = [min(cost(s, p) for p in simple_paths(s, st, v)) for v in range(1, n + 1)]
    ok = random.random() < 0.5
    if not ok: d[random.randrange(n)] += random.choice([-1, 1, 3])
    text += f'{n} {len(es)} {st}\n{" ".join(map(str, d))}\n' + ''.join('%d %d %d\n' % e for e in es)
    exp.append('DA' if ok else 'NU')
check(set(exp) == {'DA', 'NU'}, 'ambele răspunsuri')
check(run(f'{len(exp)}\n{text}').split() == exp, 'verdicte')
print('ok aleator')
