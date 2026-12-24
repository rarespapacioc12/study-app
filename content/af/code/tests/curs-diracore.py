from harness import *
from af import *

same('5 7\n1 2\n1 3\n1 4\n2 3\n2 5\n3 4\n4 5\n', 'Dirac: nu Ore: da', 'Ore fără Dirac')
same('5 8\n1 2\n1 3\n1 4\n2 3\n2 4\n3 4\n5 1\n5 2\n', 'Dirac: nu Ore: da', 'K4 și un vârf de grad 2')
same('5 5\n1 2\n2 3\n3 4\n4 5\n5 1\n', 'Dirac: nu Ore: nu', 'C5 este hamiltonian, dar condițiile nu se aplică')
same('4 4\n1 2\n2 3\n3 4\n4 1\n', 'Dirac: da Ore: da', 'C4')

random.seed(1)
for _ in range(300):
    n = random.randint(1, 7); es = rand_graph(n, random.randint(0, 21)); s = {frozenset(e) for e in es}
    d = Counter(v for e in es for v in e); V = range(1, n + 1)
    dirac = n >= 3 and min(d[v] for v in V) >= n / 2
    ore = n >= 3 and all(d[x] + d[y] >= n for x, y in combinations(V, 2) if frozenset((x, y)) not in s)
    t = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    out = run(t).split(); check(out == ['Dirac:', 'da' if dirac else 'nu', 'Ore:', 'da' if ore else 'nu'], 'condiții', t)
    check(not dirac or ore, 'Dirac implică Ore', t)
    check(not ore or hamiltonian(' '.join(f'{a}-{b}' for a, b in es)), 'teorema lui Ore', t)
print('ok aleator')
