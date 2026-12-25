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

out = verifica('P1:24 P2:3 P3:3', rr('P1:24 P2:3 P3:3', 4), 4); check('medii 5.67 15.67 3.67' in out, 'C5:22', out)
for s in ['P1:0:5 P2:1:4 P3:3:2 P4:4:1', 'P1:2:3 P2:9:4', *lot(40)]:
    for q in (1, 2, 3, 20): verifica(s, rr(s, q), q)
for s in lot(30, zero=True): verifica(s, fcfs(s), 100)
ok('RR: exemplul din curs, seturi aleatoare cu 4 cuante; cuanta mare dă FCFS')
run(code=1); run(0, inp='P1 0 3\n', code=1)
for rau in ('', 'P1 0\n', 'P1 0 0\n', 'P1 -1 3\n', 'P1 0 3 x y\n'): check(run(2, inp=rau, code=1)[1], 'mesaj de eroare', rau)
