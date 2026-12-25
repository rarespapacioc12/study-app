from harness import *
from so import *
o, _ = run(62, 10, 127); check(o == 'egal: 31 fiecare, rezervă 0\nproporțional: 4 57, rezervă 1\n', 'curs', o); o, _ = run(100, 1, 1, 1, 1, 1); check('egal: 20' in o, 'egal', o); ok('exemplele din curs')
random.seed(9)
for _ in range(200):
    s = [random.randint(1, 10**6) for _ in range(random.randint(1, 8))]; m = random.randint(1, 10**6); a = proportional(s, m)
    o, _ = run(m, *s); check(f'proporțional: {" ".join(map(str, a))}, rezervă {m - sum(a)}\n' in o, f'{m} {s}', o)
ok('200 de cazuri')
for bad in ([], [5], [5, 0], ['x', 1]): run(*bad, code=1)
ok('erori')
