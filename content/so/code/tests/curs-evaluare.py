from harness import *
from so import *
def f(q, *b):
    s = ' '.join(f'P{i}:{x}' for i, x in enumerate(b)); out, _ = run(q, *b); v = [float(l.split()[1]) for l in out.splitlines()]
    for a, g in zip(v, (fcfs(s), sjf(s), rr(s, q))): check(abs(a - avg(s, g)) < 0.0051, f'{q} {b}', out)
    return v
check(f(10, 10, 29, 3, 7, 12) == [28, 13, 23], 'C5:74'); check(f(5, 8, 20, 2, 5) == [16.5, 6, 12.25], 'exercițiul')
random.seed(4)
for _ in range(50): f(random.randint(1, 8), *[random.randint(1, 20) for _ in range(random.randint(1, 7))])
run(code=1); run(5, code=1); run(5, 3, 0, code=1)
ok('evaluare deterministă: exemplul din curs și 50 de seturi aleatoare')
