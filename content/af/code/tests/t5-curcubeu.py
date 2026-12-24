from harness import *
from af import *

same('3 2 2 1\n', '2 1')

def brut(n, a, b, c):
    r = [0] * (n + 1)
    for i in range(1, n):
        if i > 1: a, b, c = a * i % n, b * i % n, c * i % n
        for x in range(min(a, b), max(a, b) + 1): r[x] = c
    return r[1:n]
random.seed(1)
for _ in range(200):
    n = random.randint(2, 40); a, b, c = (random.randint(1, n - 1) for _ in range(3)); t = f'{n} {a} {b} {c}\n'
    check(list(map(int, run(t).split())) == brut(n, a, b, c), 'culori', t)
print('ok aleator')
check(len(run('1000003 1 1000002 5\n').split()) == 1000002, 'n mare')
print('ok n mare')
