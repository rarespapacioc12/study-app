from harness import *
from af import *

same('8 10\n1 2\n1 3\n3 1\n3 4\n4 1\n4 2\n2 5\n6 5\n5 7\n7 8\n', '1: 3 4  2: 1 4  3: 1  4: 3  5: 2 6  6:  7: 5  8: 7', 'fără arcul 8>6')
same('8 11\n1 2\n1 3\n3 1\n3 4\n4 1\n4 2\n2 5\n6 5\n5 7\n7 8\n8 6\n', '1: 3 4  2: 1 4  3: 1  4: 3  5: 2 6  6: 8  7: 5  8: 7', 'graful din curs')

random.seed(1)
for _ in range(120):
    n = random.randint(1, 6); es = rand_graph(n, random.randint(0, 12), directed=True); text = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    r = {int(l.split(':')[0]): [*map(int, l.split(':')[1].split())] for l in run(text).strip('\n').split('\n')}
    check(all((x in r[y]) == ((x, y) in es) for x in range(1, n + 1) for y in range(1, n + 1)), 'transpus', text)
print('ok aleator')
