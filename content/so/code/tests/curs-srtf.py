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

out = verifica('P1:0:8 P2:1:4 P3:2:9 P4:3:5', srtf('P1:0:8 P2:1:4 P3:2:9 P4:3:5')); check('medii 6.50' in out, 'C5:20', out)
for s in ['P1:0:6 P2:1:3 P3:2:5 P4:4:1', 'P1:0:7 P2:2:4 P3:4:1 P4:5:4', 'P1:0:4 P2:2:2', 'P1:5:4 P2:6:3', *lot(100)]:
    verifica(s, srtf(s)); check(avg(s, srtf(s)) <= avg(s, sjf(s)), 'SRTF cel mult cât SJF', s)
for s in lot(40, zero=True): check(avg(s, srtf(s)) == avg(s, sjf(s)), 'sosiri la 0: egale', s)
ok('SRTF: exemplul din curs și 100 de seturi aleatoare; media nu depășește niciodată SJF')
for rau in ('', 'P1 0\n', 'P1 0 0\n', 'P1 -1 3\n', 'P1 0 3 x y\n'): check(run(inp=rau, code=1)[1], 'mesaj de eroare', rau)
