from harness import *
from af import *

def ok(a, s, f, want=None):
    n, m = len(a), len(a[0]); text = f'{n} {m} {s[0]} {s[1]} {f[0]} {f[1]}\n' + '\n'.join(' '.join(map(str, r)) for r in a) + '\n'
    d = {(i, j): inf for i in range(n) for j in range(m) if a[i][j] == 0}; d[s] = 0
    for _ in d:   # relaxări repetate
        for (i, j) in d: d[i, j] = min([d[i, j]] + [d[c] + 1 for c in ((i+1, j), (i-1, j), (i, j+1), (i, j-1)) if c in d])
    w = -1 if d[f] == inf else d[f]; o = [*map(int, run(text).split())]; p = [*zip(o[1::2], o[2::2])]
    check(o[0] == w and (want is None or want == w), f'pași {w}', text)
    if w >= 0: check(len(p) == w + 1 and p[0] == s and p[-1] == f and all(c in d for c in p) and all(abs(x - u) + abs(y - v) == 1 for (x, y), (u, v) in zip(p, p[1:])), 'drum', text)
    else: check(not p, 'fără drum', text)
ok([[0,0,0,0,0,0,-1,0],[0,-1,-1,-1,-1,-1,-1,0],[0,0,0,0,0,0,-1,0],[-1,-1,-1,-1,-1,0,-1,0],[0,0,0,0,-1,0,0,0]], (0, 0), (0, 7), 15)
print('ok curs')
random.seed(1)
for _ in range(150):
    n, m = random.randint(1, 5), random.randint(1, 6); a = [[-1 if random.random() < .3 else 0 for _ in range(m)] for _ in range(n)]
    s, f = [(random.randrange(n), random.randrange(m)) for _ in '12']; a[s[0]][s[1]] = a[f[0]][f[1]] = 0; ok(a, s, f)
print('ok aleator')
