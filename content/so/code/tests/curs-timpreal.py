from harness import *
from so import *
def f(x, end):
    L = [y.split(':') for y in x.split()]; u = sum(Fraction(int(c), int(p)) for _, p, c in L)
    for al in ('rm', 'edf'):
        out, _ = run(al, end, inp=''.join(' '.join(y) + '\n' for y in L)); seg, miss = realtime(x, end, al); o = out.splitlines()
        check(o[0] == f'incarcare {float(u):.3f} ' + ('<= 1' if u <= 1 else '> 1'), 'încărcare', out)
        check(o[1] == 'Gantt: ' + gantt(seg), f'{al} {x}', out + gantt(seg))
        got = sorted((int(l.split()[-1]), l.split()[0]) for l in o[2:] if 'rateaza' in l)
        check(got == sorted((b, a) for a, b in miss), f'ratate {al} {x}', out + str(miss))
        if al == 'edf' and u <= 1: check(not miss, 'EDF respectă termenele la încărcare cel mult 1', out)
f('P1:50:20 P2:100:35', 200); f('P1:50:25 P2:80:35', 160); f('P1:50:25 P2:80:35', 400)
f('P1:4:1 P2:6:2 P3:12:3', 12); f('P1:6:3 P2:9:4', 18); f('P1:2:1 P2:4:3', 20)
random.seed(9)
for _ in range(100):
    f(' '.join(f'P{i}:{(p := random.randint(2, 12))}:{random.randint(1, max(1, p // 2))}' for i in range(1, random.randint(3, 5))), 60)
run(code=1); run('rm', 10, code=1); run('rm', 10, inp='P1 3 4\n', code=1); run('edf', 10, inp='P1 3\n', code=1)
ok('RM și EDF: exemplele din curs și 100 de seturi aleatoare')
