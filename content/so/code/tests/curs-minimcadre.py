from harness import *
from so import *
o, _ = run(4096, 4094, 6, 12200, 20400, 256); check(o == 'instrucțiune 2, sursă 2, destinație 2, total 6\n', 'IBM 370', o); o, _ = run(4096, 0, 6, 4096, 8192, 256); check('total 3' in o, 'aliniat', o); ok('cazul cel mai rău și cel mai bun')
random.seed(10)
for _ in range(200):
    d = random.choice([16, 64, 256]); a = [random.randint(0, 2000) for _ in range(3)]; li, lb = random.randint(1, 8), random.randint(1, 300)
    t = [len({x // d for x in range(s, s + l)}) for s, l in zip(a, (li, lb, lb))]
    o, _ = run(d, a[0], li, a[1], a[2], lb); check(o == f'instrucțiune {t[0]}, sursă {t[1]}, destinație {t[2]}, total {sum(t)}\n', str(a), o)
ok('200 de cazuri'); run(code=1); run(0, 1, 1, 1, 1, 1, code=1); ok('erori')
