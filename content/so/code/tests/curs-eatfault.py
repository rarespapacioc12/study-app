from harness import *
from so import *
o, _ = run(200, 8000000, 8000000, 0, 0.001, 10)
check('EAT: 8199.8 ns, de 41.00 ori' in o and 'p < 2.5001e-06' in o and 'peste 399990 ' in o, 'curs', o); ok('exemplul din curs')
random.seed(2)
for _ in range(100):
    m, c, d = random.randint(1, 500), random.randint(1000, 10**7), random.randint(1000, 10**7); f, p = random.random(), random.random() / 100
    o, _ = run(m, c, d, f, p, 10); s = (1 - f) * c + f * d
    check(abs(float(re.search(r'EAT: ([\d.]+)', o).group(1)) - eat_fault(p, m, s)) < 0.11, 'EAT', o)
    q = float(re.search(r'p < (\S+),', o).group(1)); check(abs(eat_fault(q, m, s) / m - 1.1) < 1e-4, 'prag', o)
ok('100 de cazuri aleatoare')
for bad in ([], [200, 8e6, 8e6, 0, 2, 10], ['x', 1, 1, 0, 0, 1], [200, 100, 100, 0, 0.1, 10]): run(*bad, code=1)
ok('erori')
