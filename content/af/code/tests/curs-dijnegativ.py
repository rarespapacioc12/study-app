from harness import *
from af import *

same('4 4 1\n1 2 2\n1 3 3\n3 2 -2\n2 4 1\n', '0 1 3 3  0 1 3 2')

random.seed(1)
gresit = done = 0
while done < 200:
    n = random.randint(1, 6); a = random.randint(1, n); lo = random.choice([0, -4])
    es = rand_graph(n, random.randint(0, 10), directed=True, weights=(lo, 9))
    if lo < 0 and done % 4: n = 6; es = [(x, y, c) for x, y, c in rand_graph(n, 20, directed=True, weights=(lo, 9)) if (x * 5 % 7) < (y * 5 % 7)]; a = 3   # fără circuite
    s = G(' '.join([str(v) for v in range(1, n + 1)] + ['%d>%d:%d' % e for e in es]), True)
    if negative_cycle(s): continue
    done += 1; d = dist(s, a); exp = [str(d[v]) for v in s.V]
    text = f'{n} {len(es)} {a}\n' + ''.join('%d %d %d\n' % e for e in es)
    out = run(text).split()
    check(out[n:] == exp, 'Bellman-Ford', text)
    if lo == 0: check(out[:n] == exp, 'Dijkstra fără costuri negative', text)
    gresit += out[:n] != exp
check(gresit > 0, 'Dijkstra greșește uneori la costuri negative')
print('ok aleator')
