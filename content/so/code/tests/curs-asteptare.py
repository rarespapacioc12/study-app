from harness import *
A = 'T1>R1 R1>T2 T2>R3 R3>T5 T2>R4 R4>T3 T2>R5 T3>R5 R5>T4 T4>R2 R2>T1'
g = lambda a: run(inp='\n'.join(x.replace('>', ' ') for x in a.split()))[0].splitlines()
check(g(A) == ['wait-for: T1>T2 T2>T3 T2>T4 T2>T5 T3>T4 T4>T1', 'pe un circuit: T1 T2 T3 T4'], 'C8:34', g(A)); ok('graful din curs')
check(g('T1>R1 R1>T2')[1] == 'pe un circuit: niciun fir', 'fără circuit'); ok('fără circuit'); check(run(inp='T1 x', code=1)[1] and run(inp='T1 T2', code=1)[1], 'greșit'); ok('intrare greșită')
