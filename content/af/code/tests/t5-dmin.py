from harness import *
from af import *
from math import prod

same('8 9\n1 2 2\n1 3 3\n2 4 3\n3 4 2\n4 5 4\n5 6 2\n5 7 3\n6 8 3\n7 8 2\n', '1 1 2 2 2 2 4')
# produse foarte apropiate: 999 * 1001 * 101 * 9901 = 10^12 - 1 < 10^12
same('8 8\n1 2 999\n2 3 1001\n3 4 101\n4 8 9901\n1 5 1000\n5 6 1000\n6 7 1000\n7 8 1000\n', '1 1 1 1 1 1 1', 'produse apropiate')
# 20 de romburi legate: 2^20 drumuri, deci contează restul modulo 104659; produsul depășește 64 de biți
es, v = [], 1
for _ in range(20): es += [(v, v+1, 9999), (v, v+2, 9999), (v+1, v+3, 10000), (v+2, v+3, 10000)]; v += 3
got = run(f'{v} {len(es)}\n' + ''.join('%d %d %d\n' % e for e in es)).split()
check(got[-1] == str(2**20 % 104659), 'modulo')

random.seed(1)
for _ in range(200):
    n = random.randint(2, 6)
    es = [(a, b, random.choice([2, 2, 3, 4, 6, 8, 9])) for a, b in rand_graph(n, random.randint(0, 12))]
    s = G(' '.join([str(v) for v in range(1, n + 1)] + ['%d-%d:%d' % e for e in es]), False)
    exp = []
    for v in range(2, n + 1):   # toate drumurile elementare, cu produsul exact
        p = [prod(s.w[e] for e in zip(q, q[1:])) for q in simple_paths(s, 1, v)]
        exp.append(str(p.count(min(p)) if p else 0))
    text = f'{n} {len(es)}\n' + ''.join('%d %d %d\n' % e for e in es)
    check(run(text).split() == exp, 'număr de drumuri', text)
print('ok aleator')
