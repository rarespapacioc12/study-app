from harness import *
from af import *

def verify(d):
    inp = f'{len(d)}\n{" ".join(map(str, d))}\n'
    out = run(inp).split('\n')
    if not graphical(d): check(out[0] == 'NU', 'trebuia NU', inp); return False
    es = [tuple(map(int, l.split())) for l in out[1:] if l]
    check(out[0] == 'DA', 'trebuia DA', inp)
    check(len({frozenset(e) for e in es}) == len(es) and all(x != y for x, y in es), 'graful nu este simplu', inp)
    check([sum(v in e for e in es) for v in range(1, len(d) + 1)] == list(d), 'grade greșite', inp)
    return True

check(verify([3, 4, 2, 1, 3, 4, 1, 2]) and verify([3, 4, 2, 1, 3, 4, 2, 1]), 'exemplul din curs')
check(not verify([3, 3, 1, 1]) and not verify([3, 3, 2, 3, 2]) and verify([0]), 'cazuri scurte')
print('ok exemplu')

# graphical folosește Erdős–Gallai; îl confirmăm prin enumerarea tuturor grafurilor cu 5 vârfuri
pairs, real = list(combinations(range(5), 2)), set()
for m in range(1 << 10):
    d = [0] * 5
    for i, (a, b) in enumerate(pairs):
        if m >> i & 1: d[a] += 1; d[b] += 1
    real.add(tuple(d))
check(all(graphical(d) == (d in real) for d in product(range(6), repeat=5)), 'referința')

random.seed(1)
yes = 0
for _ in range(300):
    n = random.randint(1, 9)
    yes += verify([random.randint(0, n if random.random() < .1 else n - 1) for _ in range(n)])
check(50 < yes < 280, 'cazuri dezechilibrate')
print('ok aleator')
