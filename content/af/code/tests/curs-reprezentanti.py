from harness import *
from af import *

def verifica(n, X):
    text = f'{n} {len(X)}\n' + ''.join(' '.join(map(str, [len(s), *s])) + '\n' for s in X)
    r = run(text).split(); v = list(map(int, r[1:]))
    ok = any(len(set(c)) == len(X) for c in product(*X))
    check((r[0] == 'DA') == ok, 'răspuns', text)
    if ok: check(len(set(v)) == len(v) == len(X) and all(a in s for a, s in zip(v, X)), 'reprezentanți', text)
    else: check(len(set(v)) == len(v) and len(set().union(*(X[i - 1] for i in v))) < len(v), 'dovada', text)
    return r

print('exemplu:', verifica(4, [[2, 3], [1, 3, 4], [2, 4]]))     # slide-ul 16, Cursul 9.2
print('contraexemplu:', verifica(4, [[2, 3], [3], [2]]))        # slide-ul 17
verifica(4, [[1], [1, 2], [1, 2], [3, 4], []])                  # desenul din slide-ul 23
random.seed(1)
for _ in range(300):
    n = random.randint(1, 5)
    verifica(n, [random.sample(range(1, n + 1), random.randint(0, min(n, 3))) for _ in range(random.randint(1, 5))])
print('ok aleator')
