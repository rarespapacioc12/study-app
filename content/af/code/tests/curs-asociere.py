from harness import *
from af import *

def verifica(a, b, C):
    p, q = len(a), len(b)
    text = f'{p} {q}\n{" ".join(map(str, a))}\n{" ".join(map(str, b))}\n' + ''.join(' '.join(map(str, l)) + '\n' for l in C)
    r = [list(map(int, l.split())) for l in run(text).splitlines()]
    F = r[1:]
    check(all(0 <= F[x][y] <= C[x][y] for x in range(p) for y in range(q)), 'c(x, y)', text)
    check(all(sum(F[x]) <= a[x] for x in range(p)) and all(sum(l[y] for l in F) <= b[y] for y in range(q)), 'c(x), c(y)', text)
    check(sum(map(sum, F)) == r[0][0], 'total', text)
    # referință: tăietura minimă; pentru produsele S rămase lângă sursă, fiecare client costă minimul dintre c(y) și ce poate primi din S
    best = min(sum(a[x] for x in range(p) if x not in S) + sum(min(b[y], sum(C[x][y] for x in S)) for y in range(q))
               for k in range(p + 1) for S in combinations(range(p), k))
    check(r[0][0] == best, f'total {r[0][0]} în loc de {best}', text)
    return best

assert verifica([5, 4], [3, 3, 4], [[2, 3, 1], [2, 1, 2]]) == 9
same('2 3\n5 4\n3 3 4\n2 3 1\n2 1 2\n', '9 1 3 1 2 0 2')
verifica([10**9] * 3, [10**9] * 3, [[10**9] * 3] * 3)

random.seed(1)
for _ in range(200):
    p, q = random.randint(1, 5), random.randint(1, 5)
    verifica([random.randint(0, 9) for _ in range(p)], [random.randint(0, 9) for _ in range(q)],
             [[random.choice((0, random.randint(0, 5))) for _ in range(q)] for _ in range(p)])
print('ok aleator')
