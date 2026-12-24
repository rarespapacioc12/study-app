from harness import *
from af import *

def verifica(p, q, es, text):
    r = [list(map(int, l.split())) for l in run(text).splitlines()]
    M = [tuple(x) for x in r[1:]]
    check(r[0][0] == len(M) and set(M) <= set(es), 'muchii', text)
    check(len({x for x, _ in M}) == len({y for _, y in M}) == len(M), 'cuplaj', text)
    best = 0                                 # forță brută: submulțimi de muchii
    def go(i, X, Y):
        nonlocal best
        best = max(best, len(X))
        for j in range(i, len(es)):
            x, y = es[j]
            if x not in X and y not in Y: go(j + 1, X | {x}, Y | {y})
    go(0, frozenset(), frozenset())
    check(len(M) == best, f'cardinal {len(M)} în loc de {best}', text)

# slide-ul 45 din Cursul 9.1
same('4 4 9\n1 1\n1 2\n2 1\n2 2\n3 1\n3 2\n4 2\n4 3\n4 4\n', '3 1 1 2 2 4 3')
# angajați și proiecte, slide-ul 10
same('5 4 11\n1 1\n1 2\n2 1\n2 2\n3 1\n3 2\n4 1\n4 3\n4 4\n5 1\n5 2\n', '3 1 1 2 2 4 3', 'angajați')
# steaua din slide-ul 15
same('1 5 5\n1 1\n1 2\n1 3\n1 4\n1 5\n', '1 1 1', 'stea')
# arborele din slide-ul 14: X = {3, 5, 7}, Y = {1, 2, 4, 6}
check(run('3 4 6\n1 1\n1 2\n1 3\n2 3\n2 4\n3 4\n').split()[0] == '3', 'arbore')

random.seed(1)
for _ in range(150):
    p, q = random.randint(1, 5), random.randint(1, 5)
    es = [(x, y) for x in range(1, p + 1) for y in range(1, q + 1) if random.random() < random.choice((.2, .4, .7))]
    verifica(p, q, es, f'{p} {q} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es))
print('ok aleator')
