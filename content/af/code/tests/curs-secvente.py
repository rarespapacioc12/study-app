from harness import *
from af import *

def expect(a, b, c): return ' '.join(f'{k}: {"DA" if v else "NU"}' for k, v in zip(('graf', 'multigraf', 'arbore'), (a, b, c)))
same('5\n3 3 2 3 2\n', expect(0, 0, 0), 'studenții')
same('4\n3 3 1 1\n', expect(0, 1, 0), 'doar multigraf')
same('8\n3 4 2 1 3 4 1 2\n', expect(1, 1, 0), 'exemplul Havel-Hakimi')
same('8\n4 4 1 1 1 1 1 1\n', expect(1, 1, 1), 'C2H6')
same('6\n4 4 1 1 1 1\n', expect(0, 1, 0), 'C2H4')
same('1\n0\n', expect(1, 1, 1), 'un vârf')

# toate grafurile, arborii și multigrafurile cu cel mult 5 vârfuri, prin enumerare
def table(n):
    pairs = list(combinations(range(n), 2)); gr, tr, mu = set(), set(), set()
    for m in range(1 << len(pairs)):
        es = [e for i, e in enumerate(pairs) if m >> i & 1]; d = [0] * n
        for a, b in es: d[a] += 1; d[b] += 1
        gr.add(tuple(d))
        if len(es) == n - 1 and len(components(' '.join(map(str, range(n))) + ' ' + ' '.join(f'{a}-{b}' for a, b in es))) == 1: tr.add(tuple(d))
    level = {(0,) * n}                      # multigraf: adăugăm pe rând câte o muchie sau buclă
    for _ in range(3 * n):
        mu |= level; nxt = set()
        for d in level:
            for a in range(n):
                for b in range(a, n):
                    x = list(d); x[a] += 1; x[b] += 1
                    if max(x) <= 5: nxt.add(tuple(x))
        level = nxt - mu
        if not level: break
    return gr, mu, tr
random.seed(1)
T = {n: table(n) for n in range(1, 6)}
for _ in range(300):
    n = random.randint(1, 5)
    d = tuple(random.randint(0, 5 if random.random() < .2 else n - 1) for _ in range(n))
    if random.random() < .3: d = random.choice(sorted(T[n][2]))
    got = run(f'{n}\n{" ".join(map(str, d))}\n').split()
    check(got == expect(*(d in t for t in T[n])).split(), f'{got}', str(d))
print('ok aleator')
