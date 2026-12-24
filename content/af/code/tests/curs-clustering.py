from harness import *
from af import *

same('10 3\ncare case ana apa este arbore martian partial sinonim minim\n', '4 care case ana apa este arbore martian partial sinonim minim')

def partitii(s, k):
    if not s: yield from ([[]] if k == 0 else []); return
    for p in partitii(s[1:], k):
        for i in range(k): yield p[:i] + [[s[0]] + p[i]] + p[i + 1:]
    for p in partitii(s[1:], k - 1): yield [[s[0]]] + p
random.seed(1)
for _ in range(120):
    n = random.randint(2, 6); k = random.randint(2, n); W = set()
    while len(W) < n: W.add(''.join(random.choice('abc') for _ in range(random.randint(1, 5))))
    W = sorted(W); random.shuffle(W); D = {(a, b): edit(a, b)[-1][-1] for a in W for b in W}
    sep = lambda p: min(D[a, b] for x, y in combinations(p, 2) for a in x for b in y)
    t = f'{n} {k}\n{" ".join(W)}\n'; L = run(t).strip().split('\n'); cls = [l.split() for l in L[1:]]
    check(len(cls) == k and sorted(sum(cls, [])) == sorted(W), 'nu este o partiție în k clase', t)
    check(int(L[0]) == sep(cls) == max(map(sep, partitii(W, k))), 'grad de separare', t)
print('ok aleator')
