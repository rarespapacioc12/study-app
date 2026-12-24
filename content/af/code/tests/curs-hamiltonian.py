from harness import *
from af import *

def text(es, n): return f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
def is_cycle(es, n, c): s = {frozenset(e) for e in es}; return len(c) == n + 1 and c[0] == c[-1] and set(c) == set(range(1, n + 1)) and all(frozenset(e) in s for e in zip(c, c[1:]))

same('5 5\n1 3\n3 4\n4 2\n2 5\n5 1\n', 'critice: eulerian: da hamiltonian: da 1 3 4 2 5 1', 'slide 3, stânga')
same('5 6\n1 2\n1 4\n2 3\n3 4\n2 5\n5 4\n', 'critice: eulerian: nu hamiltonian: nu', 'slide 3, dreapta')
same('7 10\n3 4\n3 2\n4 2\n4 1\n4 5\n4 7\n1 5\n5 7\n7 2\n7 6\n', 'critice: 7 eulerian: nu hamiltonian: nu', 'slide 9, stânga (0 devine 7)')
same('7 11\n3 6\n3 2\n6 2\n4 2\n4 1\n4 7\n4 5\n1 5\n1 7\n5 7\n2 7\n', 'critice: 2 eulerian: nu hamiltonian: nu', 'slide 9, dreapta')
petersen = [(i, i % 5 + 1) for i in range(1, 6)] + [(i, i + 5) for i in range(1, 6)] + [(6, 8), (8, 10), (10, 7), (7, 9), (9, 6)]
same(text(petersen, 10), 'critice: eulerian: nu hamiltonian: nu', 'Petersen')
dod = [(i, i % 5 + 1) for i in range(1, 6)] + [(i, i + 5) for i in range(1, 6)] + [(5 + i, 10 + i) for i in range(1, 6)] + [(10 + i, 5 + i % 5 + 1) for i in range(1, 6)] + [(10 + i, 15 + i) for i in range(1, 6)] + [(15 + i, 15 + i % 5 + 1) for i in range(1, 6)]
out = run(text(dod, 20)).split('\n'); check(out[2] == 'hamiltonian: da' and is_cycle(dod, 20, list(map(int, out[3].split()))), 'dodecaedru'); print('ok dodecaedru')

random.seed(1)
for _ in range(200):
    n = random.randint(1, 7); es = rand_graph(n, random.randint(0, 21)); s = G(' '.join([str(v) for v in range(1, n + 1)] + [f'{a}-{b}' for a, b in es]))
    out = run(text(es, n)).split('\n'); conex = len(components(s)) == 1
    check(list(map(int, out[0].split()[1:])) == (cut_vertices(s) if conex else []), 'critice', text(es, n))
    check(out[1] == 'eulerian: ' + ('da' if conex and euler(s) == 'ciclu' else 'nu'), 'eulerian', text(es, n))
    h = hamiltonian(s); check(out[2] == 'hamiltonian: ' + ('da' if h else 'nu'), 'hamiltonian', text(es, n))
    if h: check(is_cycle(es, n, list(map(int, out[3].split()))), 'ciclu', text(es, n))
print('ok aleator')
