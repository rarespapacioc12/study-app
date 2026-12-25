from harness import *
from so import *

def lin(s, prio=False):
    return ''.join(f'{n} {int(a)} {int(b)}' + (f' {int(k)}' if prio else '') + '\n' for n, a, b, k, _ in procs(s))
def verifica(s, seg, *args, prio=False):
    out, _ = run(*args, inp=lin(s, prio)); L = out.split('\n'); m = metrics(s, seg)
    check(L[0].strip() == 'Gantt: ' + gantt(seg), f'gantt {s} {args}', out + gantt(seg))
    for l, (k, v) in zip(L[1:], m.items()): check(l == f'{k} asteptare {v[0]} turnaround {v[1]} raspuns {v[2]}', f'metrici {s}', out)
    med = [float(x) for x in L[1 + len(m)].split()[1:]]
    for x, what in zip(med, ('wait', 'turnaround', 'response')): check(abs(x - avg(s, seg, what)) < 0.0051, f'medii {s}', out)
    return out
def lot(k=60, zero=False, prio=False):
    random.seed(7)
    for _ in range(k):
        yield ' '.join(f'P{i}:{0 if zero else random.randint(0, 14)}:{random.randint(1, 9)}' + (f':{random.randint(1, 4)}' if prio else '') for i in range(1, random.randint(2, 7)))

verifica('P1:24 P2:3 P3:3', fcfs('P1:24 P2:3 P3:3'), 'fcfs')
out = verifica('P1:6 P2:8 P3:7 P4:3', sjf('P1:6 P2:8 P3:7 P4:3'), 'sjf'); check('medii 7.00 13.00 7.00' in out, 'C5:15', out)
for s in ['P1:0:7 P2:2:4 P3:3:1 P4:15:3', 'P1:0:20 P2:1:1 P3:1:1 P4:1:1 P5:1:1', 'P1:0:7 P2:2:4 P3:4:1 P4:5:4', 'P1:3:2 P2:9:1', *lot()]:
    verifica(s, fcfs(s), 'fcfs'); verifica(s, sjf(s), 'sjf')
ok('FCFS și SJF: exemplele din curs și 60 de seturi aleatoare, la fel ca so.py')
run(code=1); run('rr', inp='P1 0 3\n', code=1)
for rau in ('', 'P1 0\n', 'P1 0 0\n', 'P1 -1 3\n', 'P1 0 3 x y\n'): check(run('fcfs', inp=rau, code=1)[1], 'mesaj de eroare', rau)
