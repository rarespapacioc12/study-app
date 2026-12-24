from harness import *
from af import *

def legate(es, s, t):
    c, st = {s}, [s]
    while st:
        u = st.pop()
        for x, y in es:
            for a, b in ((x, y), (y, x)):
                if a == u and b not in c: c.add(b); st.append(b)
    return t in c

def verifica(n, es, s, t):
    text = f'{n} {len(es)} {s} {t}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    r = [list(map(int, l.split())) for l in run(text).splitlines()]
    k, L = r[0][0], r[1:]
    ms = [tuple(sorted(e)) for d in L for e in zip(d, d[1:])]
    check(len(L) == k and all(d[0] == s and d[-1] == t and len(set(d)) == len(d) for d in L), 'lanțuri elementare', text)
    check(len(set(ms)) == len(ms) and set(ms) <= {tuple(sorted(e)) for e in es}, 'muchie-disjuncte', text)
    # referință: cel mai mic număr de muchii care separă s de t (forță brută)
    best = next(j for j in range(len(es) + 1) for F in combinations(es, j) if not legate([e for e in es if e not in F], s, t))
    check(k == best, f'{k} în loc de {best}', text)
    return k

check(verifica(4, [(1, 2), (1, 3), (2, 3), (2, 4), (3, 4)], 1, 4) == 2, 'exemplu')
print('exemplu:', run('4 5 1 4\n1 2\n1 3\n2 3\n2 4\n3 4\n').splitlines())
random.seed(1)
for _ in range(200):
    n = random.randint(2, 6)
    es = [e if random.random() < .5 else e[::-1] for e in rand_graph(n, random.randint(0, 10))]
    s, t = random.sample(range(1, n + 1), 2)
    verifica(n, es, s, t)
print('ok aleator')
