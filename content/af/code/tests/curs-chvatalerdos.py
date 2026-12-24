from harness import *
from af import *

# slide 27: vârfurile 0, 2, 3, 5, 1, 7, 8 devin 1, 2, 3, 4, 5, 6, 7
same('7 8\n1 2\n1 4\n2 3\n3 5\n4 5\n5 7\n5 6\n7 6\n', 'K = 1 alfa = 3 teorema nu se aplica', 'slide 27')
same('4 6\n1 2\n1 3\n1 4\n2 3\n2 4\n3 4\n', 'K = 3 alfa = 1 hamiltonian, din teorema', 'K4')
petersen = [(i, i % 5 + 1) for i in range(1, 6)] + [(i, i + 5) for i in range(1, 6)] + [(6, 8), (8, 10), (10, 7), (7, 9), (9, 6)]
same('10 15\n' + ''.join(f'{a} {b}\n' for a, b in petersen), 'K = 3 alfa = 4 teorema nu se aplica', 'Petersen')

random.seed(1)
for _ in range(200):
    n = random.randint(1, 7); es = rand_graph(n, random.randint(0, 21)); V = range(1, n + 1); S = {frozenset(e) for e in es}
    def con(W):
        W = set(W); st = [min(W)]; seen = set(st)
        while st:
            u = st.pop()
            for v in W - seen:
                if frozenset((u, v)) in S: seen.add(v); st.append(v)
        return seen == W
    K = next((k for k in range(n - 1) for X in combinations(V, k) if not con(set(V) - set(X))), n - 1)
    A = max(k for k in range(n + 1) for X in combinations(V, k) if not any(frozenset(p) in S for p in combinations(X, 2)))
    t = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es); out = run(t).split('\n')
    check(out[:2] == [f'K = {K}', f'alfa = {A}'], f'K={K} alfa={A}', t)
    app = n >= 3 and K >= A; check(('din teorema' in out[2]) == app, 'mesaj', t)
    if app: check(hamiltonian(' '.join(f'{a}-{b}' for a, b in es)), 'teorema', t)
print('ok aleator')
