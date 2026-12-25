from harness import *
from so import *
def g(arce): return run(inp='\n'.join(a.replace('>', ' ') for a in arce.split()))[0].strip()
G8 = 'T1>R1 R1>T2 T2>R3 R3>T3 R2>T1 R2>T2'
G9, G10 = G8 + ' T3>R2', 'T1>R1 R1>T2 R1>T3 T3>R2 R2>T1 R2>T4'
check(g(G8) == 'fără circuit', 'C8:8'); check(g(G9).startswith('circuit:'), 'C8:9'); check(g(G10) == 'circuit: T1 R1 T3 R2 T1', 'C8:10', g(G10)); ok('grafurile din curs')
check(g('R1>T1 T2>R1 T1>R2 T2>R2') == 'fără circuit', 'C8:22'); check(g('R1>T1 T2>R1 T1>R2 R2>T2').startswith('circuit:'), 'C8:23'); ok('arcele de revendicare')
for _ in range(60):
    a = ' '.join({f'{x}>{y}' for x, y in ((random.choice('ABCDEFG'), random.choice('ABCDEFG')) for _ in range(random.randint(1, 9)))})
    o = g(a); check(o.startswith('circuit:') == has_cycle(a), 'grafuri întâmplătoare', a)
    if o.startswith('circuit:'):
        d = o.split()[1:]; check(d[0] == d[-1] and all(f'{x}>{y}' in a.split() for x, y in zip(d, d[1:])), 'circuitul există', o)
ok('grafuri întâmplătoare'); check(run(inp='T1', code=1)[1], 'intrare greșită'); ok('intrare greșită')
