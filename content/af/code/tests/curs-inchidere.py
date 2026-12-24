from harness import *
from af import *

same('5 7\n1 2\n1 3\n1 4\n2 3\n2 5\n3 4\n4 5\n', 'adaug 1 5 adaug 2 4 adaug 3 5 inchiderea este graf complet')
same('5 5\n1 2\n2 3\n3 4\n4 5\n5 1\n', 'inchiderea nu este graf complet', 'C5')

random.seed(1)
for _ in range(200):
    n = random.randint(3, 7); es = rand_graph(n, random.randint(0, 21)); t = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    out = run(t).strip().split('\n'); added = [tuple(map(int, l.split()[1:])) for l in out[:-1]]
    # referință: aceeași închidere, cu perechile luate în ordine aleatoare
    s = {frozenset(e) for e in es}
    while True:
        d = Counter(v for e in s for v in e); ok = [p for p in combinations(range(1, n + 1), 2) if frozenset(p) not in s and d[p[0]] + d[p[1]] >= n]
        if not ok: break
        s.add(frozenset(random.choice(ok)))
    check({frozenset(e) for e in es + added} == s and len(added) == len(s) - len(es), 'închidere', t)
    check(out[-1] == ('inchiderea este graf complet' if len(s) == n * (n - 1) // 2 else 'inchiderea nu este graf complet'), 'mesaj', t)
    h = lambda q: hamiltonian(' '.join([str(v) for v in range(1, n + 1)] + ['%d-%d' % tuple(e) for e in q]))
    if n <= 6: check(h(s) == h(es), 'Bondy-Chvátal', t)
print('ok aleator')
