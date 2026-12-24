from harness import *
from af import *

same('orientat 6 9\n1 2\n1 3\n3 1\n1 5\n2 3\n2 4\n4 6\n6 2\n5 6\n', '1 1 3 4  2 2 2 4  3 2 1 3  4 1 1 2  5 1 1 2  6 2 1 3  s- 1 1 1 2 2 2  s+ 1 1 1 1 2 3', 'fără arcul 6>5')
same('orientat 6 10\n1 2\n1 3\n3 1\n1 5\n2 3\n2 4\n4 6\n6 2\n5 6\n6 5\n', '1 1 3 4  2 2 2 4  3 2 1 3  4 1 1 2  5 2 1 3  6 2 2 4  s- 1 1 2 2 2 2  s+ 1 1 1 2 2 3', 'graful din curs')
same('neorientat 6 12\n1 1\n1 3\n1 3\n1 2\n1 5\n2 3\n2 4\n2 6\n4 6\n5 6\n5 6\n5 6\n', '1 6 2 4 3 3 4 2 5 4 6 5 s 2 3 4 4 5 6', 'multigraful din curs')

random.seed(1)
for _ in range(120):
    n = random.randint(1, 6); d = random.random() < .5
    es = [(random.randint(1, n), random.randint(1, n)) for _ in range(random.randint(0, 9))]
    text = f'{"orientat" if d else "neorientat"} {n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    r = degrees(' '.join([*map(str, range(1, n + 1)), *(f'{x}{">" if d else "-"}{y}' for x, y in es)]) if es else G(' '.join(map(str, range(1, n + 1))), d))
    if d: w = [z for v in r for z in (v, *r[v], sum(r[v]))] + ['s-', *sorted(a for a, _ in r.values()), 's+', *sorted(b for _, b in r.values())]
    else: w = [z for v in r for z in (v, r[v])] + ['s', *sorted(r.values())]
    check(run(text).split() == [*map(str, w)], 'grade', text)
print('ok aleator')
