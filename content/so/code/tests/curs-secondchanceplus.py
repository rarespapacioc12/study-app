from harness import *
from so import *
P = ['00', '01', '10', '11']
for n in range(1, 5):
    for b in product(P, repeat=n):
        for a in range(n):
            o, _ = run(a + 1, *b); best = min(b); d = next(d for d in range(n) if b[(a + d) % n] == best); v = (a + d) % n
            check(f'victima: poziția {v + 1}, turul {P.index(best) + 1}, ' in o and ('se scrie' in o) == (best[1] == '1'), f'{a} {b}', o)
ok('victima este prima din clasa minimă, toate cazurile până la 4 pagini')
o, _ = run(2, '10', '11', '01', '10', '01'); check(o == 'victima: poziția 3, turul 2, se scrie pe disc\nbiți: 10 01 01 10 01\n', 'exemplul', o); ok('exemplul din enunț')
for bad in ([], [3, '00', '01'], [1, '02'], [1, '000']): run(*bad, code=1)
ok('erori')
