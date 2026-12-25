from harness import *
from so import *
def f(*p):
    p = sorted(p, key=lambda x: x[0]); out, _ = run(*[f'{a}:{b}' for a, b in p]); v = [float(l.split('= ')[1]) for l in out.splitlines()]
    s = ' '.join(f'P{i}:{a}:{b}' for i, (a, b) in enumerate(p)); g = fcfs(s)
    check(v[0] == v[3], 'n = lambda W', out); check(abs(v[2] - avg(s, g)) < 0.00051 and abs(v[1] - len(p) / g[-1][2]) < 0.00051, 'W, lambda', out); return v
print(f((0, 4), (1, 3), (2, 1), (6, 2)))
random.seed(2)
for _ in range(50): f(*[(random.randint(0, 30), random.randint(1, 9)) for _ in range(random.randint(1, 9))])
run(code=1); run('3', code=1); run('0:0', code=1)
ok('formula lui Little pe 50 de simulări')
