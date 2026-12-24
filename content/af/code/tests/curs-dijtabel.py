from harness import *
from af import *

EX = '6 10 1 6\n1 2 15\n1 3 11\n3 5 8\n3 6 9\n5 2 10\n5 6 20\n2 4 3\n2 6 2\n6 2 5\n6 4 2\n'
same(EX.replace('6 10', '6 11', 1) + '4 6 1\n', '''start: 0/0 inf/0 inf/0 inf/0 inf/0 inf/0
1: - 15/1 11/1 inf/0 inf/0 inf/0
3: - 15/1 - inf/0 19/3 20/3
2: - - - 18/2 19/3 17/2
6: - - - 18/2 19/3 -
4: - - - - 19/3 -
5: - - - - - -
17: 1 2 6''')

random.seed(1)
for _ in range(150):
    n = random.randint(1, 6); a, b = random.randint(1, n), random.randint(1, n)
    es = rand_graph(n, random.randint(0, 14), directed=True, weights=(1, 9))
    text = f'{n} {len(es)} {a} {b}\n' + ''.join('%d %d %d\n' % e for e in es)
    s = G(' '.join([str(v) for v in range(1, n + 1)] + ['%d>%d:%d' % e for e in es]), True); d = dist(s, a)
    out = run(text).strip().split('\n')
    sel = [int(l.split(':')[0]) for l in out[1:-1]]
    check(sorted(sel) == [v for v in s.V if d[v] < inf] and [d[v] for v in sel] == sorted(d[v] for v in sel), 'ordinea selectării', text)
    for i, l in enumerate(out[1:-1]):   # la selectare, eticheta este chiar distanța
        check(out[i].split(': ')[1].split()[sel[i] - 1].split('/')[0] == str(d[sel[i]]), 'eticheta', text)
    if d[b] == inf: check(out[-1] == 'nu exista drum', 'fără drum', text)
    else:
        c, p = out[-1].split(':'); p = list(map(int, p.split()))
        check(int(c) == d[b] == cost(s, p) and p[0] == a and p[-1] == b, 'drumul', text)
print('ok aleator')
