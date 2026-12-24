from harness import *
from af import *

same('5 8\n1 3 -3\n1 5 7\n3 2 -2\n3 4 7\n5 1 4\n5 2 3\n5 3 4\n4 5 3\n', '-5 -3 4 7')
same('3 3\n1 2 1\n2 3 -3\n3 2 2\n', 'Ciclu negativ!', 'circuit negativ')
same('3 2\n2 3 -5\n3 2 1\n', '-1 -1', 'circuit negativ inaccesibil din 1')
same('1 0\n', '', 'un singur vârf')

random.seed(1)
neg = 0
for _ in range(250):
    n = random.randint(1, 6)
    es = rand_graph(n, random.randint(0, 12), directed=True, weights=(-3, 9))
    text = f'{n} {len(es)}\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es)
    s = ' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}>{y}:{c}' for x, y, c in es)
    d = floyd(s)
    if any(d[1, v] < inf and d[v, v] < 0 for v in range(1, n + 1)): want = ['Ciclu', 'negativ!']; neg += 1
    else: want = [str(-1 if d[1, v] == inf else d[1, v]) for v in range(2, n + 1)]
    check(run(text).split() == want, 'distanțe', text)
check(20 < neg < 230, 'cazuri variate')
print('ok aleator')
