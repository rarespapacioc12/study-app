from harness import *
from af import *

def conex(n, es):
    c, st = {1}, [1]
    while st:
        u = st.pop()
        for x, y in es:
            for a, b in ((x, y), (y, x)):
                if a == u and b not in c: c.add(b); st.append(b)
    return len(c) == n

def text(n, es): return f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
same(text(5, [(1, 2), (2, 3), (1, 3), (3, 4), (4, 5), (3, 5)]), 2)
same(text(3, [(1, 2), (2, 3)]), 1, 'arbore')
same(text(4, list(combinations(range(1, 5), 2))), 3, 'K4')
random.seed(1)
for _ in range(200):
    n = random.randint(2, 6)
    es = rand_graph(n, random.randint(0, 12))
    best = next(j for j in range(len(es) + 1) for F in combinations(es, j) if not conex(n, [e for e in es if e not in F]))
    check(run(text(n, es)).split() == [str(best)], f'trebuia {best}', text(n, es))
print('ok aleator')
