from harness import *
from af import *

same('10 12\n1 2\n2 3\n3 4\n4 5\n5 6\n6 7\n7 8\n8 9\n9 10\n10 1\n1 4\n5 8\n', '2-conex: da K1,3 indus: da Z1 indus: nu teorema nu se aplica', 'slide 30')
same('4 5\n1 2\n2 3\n3 4\n4 1\n1 3\n', '2-conex: da K1,3 indus: nu Z1 indus: nu hamiltonian, din teorema', 'K4 fără o muchie')

random.seed(1); hits = 0
for _ in range(300):
    n = random.randint(1, 7); es = rand_graph(n, random.choice([random.randint(0, 21), n * (n - 1) // 2 - random.randint(0, 3)])); V = range(1, n + 1); S = {frozenset(e) for e in es}
    s = G(' '.join([str(v) for v in V] + [f'{a}-{b}' for a, b in es])); two = n >= 3 and len(components(s)) == 1 and not cut_vertices(s)
    ind = lambda deg: any(sorted(sum(frozenset((a, b)) in S for b in X if b != a) for a in X) == deg for X in combinations(V, 4))
    k, z = ind([1, 1, 1, 3]), ind([1, 2, 2, 3])
    t = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es); out = run(t).strip().split('\n'); yn = lambda x: 'da' if x else 'nu'
    app = two and not k and not z; hits += app
    check(out == [f'2-conex: {yn(two)}', f'K1,3 indus: {yn(k)}', f'Z1 indus: {yn(z)}', 'hamiltonian, din teorema' if app else 'teorema nu se aplica'], 'ipoteze', t)
    if app: check(hamiltonian(s), 'teorema', t)
check(hits > 10, 'prea puține cazuri în care teorema se aplică')
print('ok aleator')
