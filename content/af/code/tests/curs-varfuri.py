from harness import *
from af import *

def verifica(n, es, s, t):
    text = f'{n} {len(es)} {s} {t}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    r = [list(map(int, l.split())) for l in run(text).splitlines()]
    k, L = r[0][0], r[1:]
    interne = [v for d in L for v in d[1:-1]]
    check(len(L) == k and all(d[0] == s and d[-1] == t and len(set(d)) == len(d) for d in L), 'drumuri', text)
    check(all(e in es for d in L for e in zip(d, d[1:])) and len({tuple(d) for d in L}) == k, 'arce', text)
    check(len(set(interne)) == len(interne), 'vârfuri interne comune', text)
    # referință: cea mai mare familie de drumuri elementare fără vârfuri interne comune (forță brută)
    D = [frozenset(d[1:-1]) for d in simple_paths(G(' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}>{y}' for x, y in es)), s, t)]
    def go(i, luate):
        return max([0] + [1 + go(j + 1, luate | D[j]) for j in range(i, len(D)) if not D[j] & luate])
    best = go(0, frozenset())
    check(k == best, f'{k} în loc de {best}', text)
    return k

g9 = [(9, 1), (9, 2), (9, 3), (1, 5), (2, 5), (3, 7), (5, 6), (5, 8), (6, 4), (6, 10), (4, 10), (4, 8), (7, 8), (8, 10)]
check(verifica(10, g9, 9, 10) == 2, 'slide 93')
print('slide 93:', run('10 14 9 10\n' + ''.join(f'{x} {y}\n' for x, y in g9)).splitlines())
# arc-disjuncte 2, dar toate trec prin 3
check(verifica(5, [(1, 2), (1, 3), (2, 3), (3, 4), (3, 5), (4, 5)], 1, 5) == 1, 'fluture')
random.seed(1)
for _ in range(200):
    n = random.randint(2, 6)
    es = rand_graph(n, random.randint(0, 13), directed=True)
    s, t = random.sample(range(1, n + 1), 2)
    verifica(n, es, s, t)
print('ok aleator')
