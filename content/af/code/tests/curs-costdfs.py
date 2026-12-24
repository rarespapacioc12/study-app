from harness import *
from af import *

same('5 7\n1 2\n1 5\n2 5\n2 4\n2 3\n3 4\n4 5\n', '25 14 35', 'graful din curs')

random.seed(1)
for _ in range(120):
    n = random.randint(1, 9); es = rand_graph(n, random.randint(0, 15)); text = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    check([*map(int, run(text).split())] == [n * n, 2 * len(es), n * len(es)], 'n², 2m, nm', text)
print('ok aleator')
