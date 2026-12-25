from harness import *
from so import *
for m, L, r, k in ((12, 4, 10, 5), (7, 3, 4, 4), (1, 1, 3, 2)):
    o, _ = run(m, L, r, k)
    for q, x in enumerate(o.splitlines(), 1):
        s = [p * L + i for _ in range(r) for i in range(L) for p in range(q)]; f = faults(lru(s, m))
        check(x == f'procese {q}, D={q * L} {">" if q * L > m else "<="} m={m}, page faults {f} din {len(s)} ({100 * f / len(s):.0f}%)', x, o)
    print(o)
ok('LRU global, față de so.py')
for bad in ([], [0, 1, 1, 1], [1, 1, 1, 'x']): run(*bad, code=1)
ok('erori')
