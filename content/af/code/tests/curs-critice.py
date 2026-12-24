from harness import *
from af import *

same('8 10\n1 2\n1 7\n2 7\n7 8\n2 6\n6 3\n6 5\n3 5\n3 4\n4 5\n',
     '1/1 2/1 4/3 5/3 6/3 3/3 3/1 4/4 muchii critice: 2-6 7-8 puncte critice: 2 6 7', 'exemplul din curs')
same('1 0\n', '1/1 muchii critice: puncte critice:', 'un vârf')

random.seed(1)
for _ in range(250):
    n = random.randint(1, 8)
    es = rand_graph(n, random.randint(0, 11), connected=random.random() < .5)
    s = G(' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}-{y}' for x, y in es), False)
    inp = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    _, b, c = run(inp).strip('\n').split('\n')
    check({frozenset(map(int, e.split('-'))) for e in b.split()[2:]} == set(map(frozenset, bridges(s))), 'muchii critice', inp)
    check(list(map(int, c.split()[2:])) == cut_vertices(s), 'puncte critice', inp)
print('ok aleator')
