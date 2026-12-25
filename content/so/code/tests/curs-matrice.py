from harness import *
from so import *
for a, e in (((128, 128, 1), (16384, 128)), ((128, 128, 127), (16384, 128)), ((128, 128, 128), (128, 128))):
    o, _ = run(*a); check(o == f'pe coloane: {e[0]} page faults\npe linii: {e[1]} page faults\n', str(a), o)
ok('exemplul din curs, cu 1, 127 și 128 de cadre'); random.seed(17)
for _ in range(60):
    n, e, c = random.randint(1, 14), random.randint(1, 30), random.randint(1, 16)
    w = [faults(lru(s, c)) for s in ([(i * n + j) // e for j in range(n) for i in range(n)], [(i * n + j) // e for i in range(n) for j in range(n)])]
    o, _ = run(n, e, c); check(o == f'pe coloane: {w[0]} page faults\npe linii: {w[1]} page faults\n', f'{n} {e} {c}', o)
o, _ = run(8, 16, 2); print(o); ok('60 de cazuri față de lru din so.py')
for bad in ([], [0, 1, 1], [1000, 1, 1]): run(*bad, code=1)
ok('erori')
