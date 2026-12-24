from harness import *
from af import *

def ok(n, es, want):
    text = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es); o = run(text).split()
    if not want: return check(o == ['NU'], 'fără ciclu', text)
    c = [*map(int, o)]; E = {frozenset(e) for e in es}
    check(c[0] == c[-1] and sorted(c[1:]) == [*range(1, n + 1)] and all(frozenset(e) in E for e in zip(c, c[1:])), 'ciclu', text + str(o))
D = [(i, i % 5 + 1) for i in range(1, 6)] + [(6 + i, 6 + (i + 1) % 10) for i in range(10)] + [(16 + i, 16 + (i + 1) % 5) for i in range(5)] + [(i + 1, 6 + 2 * i) for i in range(5)] + [(16 + i, 7 + 2 * i) for i in range(5)]
check(len(D) == 30 and all(sum(v in e for e in D) == 3 for v in range(1, 21)), 'dodecaedrul are 20 de vârfuri de grad 3')
ok(20, D, True); print('ok dodecaedru')
random.seed(1)
for _ in range(150):
    n = random.randint(1, 6); es = rand_graph(n, random.randint(0, 11))
    ok(n, es, hamiltonian(G(' '.join([*map(str, range(1, n + 1)), *(f'{x}-{y}' for x, y in es)]))))
print('ok aleator')
