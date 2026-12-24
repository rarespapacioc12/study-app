from harness import *
from af import *

same('6 8 1 6 2 0\n1 2 1\n1 3 1\n2 4 1\n2 5 4\n3 4 2\n3 5 9\n4 6 1\n5 6 1\n', '10', 'exemplul din PDF')
same('5 6 1 5 2 0\n1 2 1\n1 3 1\n2 4 1\n3 4 1\n4 5 1\n4 5 1\n', '6', 'vârf comun permis')
same('5 6 1 5 2 1\n1 2 1\n1 3 1\n2 4 1\n3 4 1\n4 5 1\n4 5 1\n', 'imposibil', 'vârf comun interzis')
random.seed(1); gasite = 0
for i in range(300):
    n = random.randint(2, 6); es = rand_graph(n, random.randint(3, 13), directed=True, weights=(0, 9)); s, t = random.sample(range(1, n + 1), 2); k = random.randint(1, 3); vf = i % 2
    H = G(' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}>{y}:{c}' for x, y, c in es), True)
    text = f'{n} {len(es)} {s} {t} {k} {vf}\n' + ''.join('%d %d %d\n' % e for e in es)
    parti = [(cost(H, p), set(p[1:-1]) if vf else set(), set(zip(p, p[1:]))) for p in simple_paths(H, s, t)]
    def go(i, k, v, e):
        if k == 0: return 0
        return min((parti[j][0] + go(j + 1, k - 1, v | parti[j][1], e | parti[j][2]) for j in range(i, len(parti)) if not parti[j][1] & v and not parti[j][2] & e), default=inf)
    b = go(0, k, set(), set()); gasite += b < inf
    check(run(text).split() == ['imposibil' if b == inf else str(b)], 'cost', text)
check(gasite > 60, 'destule cazuri posibile')
print('ok aleator')
