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

for s in ['P1:0:30 P2:0:6 P3:10:12', 'P1:0:40 P2:0:5 P3:12:20 P4:30:8', 'P1:3:50', 'P1:0:8 P2:0:24 P3:0:25']: verifica(s, mlfq(s))
random.seed(5)
for _ in range(80):
    s = ' '.join(f'P{i}:{random.randint(0, 60)}:{random.randint(1, 45)}' for i in range(1, random.randint(2, 6))); verifica(s, mlfq(s))
ok('MLFQ 8/16/FCFS: exemplele și 80 de seturi aleatoare')
for rau in ('', 'P1 0\n', 'P1 0 0\n', 'P1 -1 3\n', 'P1 0 3 x y\n'): check(run(inp=rau, code=1)[1], 'mesaj de eroare', rau)
