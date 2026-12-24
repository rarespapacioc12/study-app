from harness import *
from af import *

same('6 5\n1 2\n1 3\n2 4\n1 4\n5 6', '1 1')

random.seed(1)
for _ in range(150):
    n = random.randint(1, 5); es = rand_graph(n, random.randint(0, 8))
    text = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    # forță brută: arborele pe n vârfuri cu cele mai multe muchii comune cu graful
    allp = [(x, y) for x in range(1, n + 1) for y in range(x + 1, n + 1)]
    best = 0
    for t in combinations(allp, n - 1):
        if len(components(' '.join([*map(str, range(1, n + 1)), *(f'{x}-{y}' for x, y in t)]))) == 1: best = max(best, len(set(t) & set(es)))
    check(run(text).split() == [str(len(es) - best), str(n - 1 - best)], 'eliminate și adăugate', text)
print('ok aleator')
