from harness import *
from af import *

def ok(M, want=None):
    n = len(M); text = f'{n}\n' + '\n'.join(' '.join(map(str, r)) for r in M) + '\n'; o = [*map(int, run(text).split())]
    p = [*zip(o[1::2], o[2::2])]; cells = [(i, j) for i in range(n) for j in range(n) if M[i][j]]
    if want is None: want = max(k for k in range(n + 1) if any(len({a for a, _ in c}) == len({b for _, b in c}) == k for c in combinations(cells, k)))
    check(o[0] == want == len(p) and all(M[a-1][b-1] for a, b in p) and len({a for a, _ in p}) == len({b for _, b in p}) == want, f'ture {want}', text + str(o))
ok([[1,0,1,0],[0,1,1,0],[1,0,0,1],[0,1,0,1]], 4)
print('ok curs')
random.seed(1)
for _ in range(120):
    n = random.randint(1, 4); q = random.random(); ok([[int(random.random() < q) for _ in range(n)] for _ in range(n)])
print('ok aleator')
