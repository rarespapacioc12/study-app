from harness import *
from af import *

same('5 5 1\n1 5\n1 3\n4 1\n1 4\n5 4\n5', '2 2 3')

random.seed(1)
for _ in range(150):
    n = random.randint(1, 7); es = rand_graph(n, random.randint(0, 12), directed=True); P = random.sample(range(1, n + 1), random.randint(1, n))
    text = f'{n} {len(es)} {len(P)}\n' + ''.join(f'{x} {y}\n' for x, y in es) + ' '.join(map(str, P)) + '\n'
    h = G(' '.join([*map(str, range(1, n + 1)), *(f'{x}>{y}' for x, y in es)]), True)
    bad = [v for v in range(1, n + 1) if not reach(h, v) & set(P)]
    check(run(text).split() == [str(len(bad)), *map(str, bad)], 'vârfuri fără berărie', text)
print('ok aleator')
