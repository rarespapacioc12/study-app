from harness import *
from af import *

same('6 8\n1 5\n1 6\n3 2\n3 5\n4 2\n5 2\n5 4\n6 2\n', '1 3 6 5 4 2', 'graful din curs')
same('6 7\n1 2\n2 3\n2 4\n2 5\n4 5\n4 6\n6 3\n', '1 2 4 5 6 3', 'activități')
# formulele: B1=1, C1=2, B2=3, C2=4, D2=5
same('5 5\n1 3\n5 3\n3 4\n2 5\n4 5\n', 'circuit', 'formule circulare')

random.seed(1)
cyc = 0
for _ in range(250):
    n = random.randint(1, 7)
    es = rand_graph(n, random.randint(0, 9), directed=True)
    if es and random.random() < .1: es.append((es[0][0], es[0][0]))
    s = G(' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}>{y}' for x, y in es), True)
    inp = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    out = run(inp).split()
    if is_dag(s): check(is_topo(s, list(map(int, out))), f'sortare: {out}', inp)
    else: cyc += 1; check(out == ['circuit'], 'circuit nedetectat', inp)
check(40 < cyc < 210, 'cazuri dezechilibrate')
print('ok aleator')
