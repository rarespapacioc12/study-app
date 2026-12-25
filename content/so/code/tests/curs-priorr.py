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

s = 'P1:0:4:3 P2:0:5:2 P3:0:8:2 P4:0:7:1 P5:0:3:3'
out = verifica(s, prio_rr(s, 2), 2, prio=True); check('P4:0-7 P2:7-9 P3:9-11 P2:11-13 P3:13-15 P2:15-16 P3:16-20 P1:20-22 P5:22-24 P1:24-26 P5:26-27' in out, 'C5:27', out)
for s in ['P1:0:5:2 P2:0:3:1 P3:0:4:2 P4:0:6:1 P5:0:2:3', *lot(40, zero=True, prio=True)]:
    for q in (1, 2, 3): verifica(s, prio_rr(s, q), q, prio=True)
ok('prioritate cu RR: exemplul din curs și 40 de seturi aleatoare')
run(code=1); run(2, inp='P1 3 1 1\n', code=1)
for rau in ('', 'P1 0\n', 'P1 0 0\n', 'P1 -1 3\n', 'P1 0 3 x y\n'): check(run(2, inp=rau, code=1)[1], 'mesaj de eroare', rau)
