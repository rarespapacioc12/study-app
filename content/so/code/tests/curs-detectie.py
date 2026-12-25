from harness import *
from so import *
AL = [[0, 1, 0], [2, 0, 0], [3, 0, 3], [2, 1, 1], [0, 0, 2]]; RQ = [[0, 0, 0], [2, 0, 2], [0, 0, 0], [1, 0, 0], [0, 0, 2]]
def da(av, al, rq): return run(inp='\n'.join(' '.join(map(str, r)) for r in [[len(al), len(av)], av, *al, *rq]))[0].splitlines()
check(da([0, 0, 0], AL, RQ) == ['termină: T0 T2 T1 T3 T4', 'fără deadlock'], 'C8:38', da([0, 0, 0], AL, RQ)); RQ[2] = [0, 0, 1]
check(da([0, 0, 0], AL, RQ) == ['termină: T0', 'deadlock: T1 T2 T3 T4'] + [f'dacă oprim T{i}, rămân blocate: 0' for i in range(1, 5)], 'C8:39', da([0, 0, 0], AL, RQ)); ok('exemplul din curs')
for _ in range(100):
    n, m = random.randint(1, 5), random.randint(1, 3); al = [[random.randint(0, 2) for _ in range(m)] for _ in range(n)]; rq = [[random.randint(0, 3) for _ in range(m)] for _ in range(n)]; av = [random.randint(0, 1) for _ in range(m)]
    o, d = da(av, al, rq), deadlocked(av, al, rq); check(o[1] == ('deadlock: ' + ' '.join(f'T{i}' for i in d) if d else 'fără deadlock'), 'întâmplător', (av, al, rq, o))
ok('stări întâmplătoare'); check(run(inp='1 1', code=1)[1], 'greșit'); ok('date greșite')
