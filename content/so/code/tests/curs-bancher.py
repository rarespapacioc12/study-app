from harness import *
from so import *
AV, AL, MX = [3, 3, 2], [[0, 1, 0], [2, 0, 0], [3, 0, 2], [2, 1, 1], [0, 0, 2]], [[7, 5, 3], [3, 2, 2], [9, 0, 2], [2, 2, 2], [4, 3, 3]]
def da(av, al, mx, cer=()): return run(inp='\n'.join(' '.join(map(str, r)) for r in [[len(al), len(av)], av, *al, *mx, *cer]))[0].splitlines()
o = da(AV, AL, MX, [[1, 1, 0, 2], [4, 3, 3, 0], [0, 0, 2, 0]])
check(o[:6] == ['Need T0: 7 4 3', 'Need T1: 1 2 2', 'Need T2: 6 0 0', 'Need T3: 0 1 1', 'Need T4: 4 3 1', 'stare sigură: T1 T3 T0 T2 T4'], 'C8:30', o)
check(o[6:] == ['cererea lui T1: acordată, T1 T3 T0 T2 T4', 'cererea lui T4: așteaptă, resurse insuficiente', 'cererea lui T0: așteaptă, starea ar fi nesigură'], 'C8:31', o); ok('exemplul din curs')
check(is_safe_seq(AV, AL, MX, [1, 3, 4, 2, 0]) and is_safe_seq([2, 3, 0], [[0, 1, 0], [3, 0, 2], *AL[2:]], MX, [1, 3, 4, 0, 2]), 'secvențele din curs'); ok('secvențele din curs')
check(da([3], [[3], [2], [2]], [[9], [4], [7]], [[0, 1]]) == ['Need T0: 6', 'Need T1: 2', 'Need T2: 5', 'stare sigură: T1 T2 T0', 'cererea lui T0: așteaptă, starea ar fi nesigură'], 'un tip'); check('stare nesigură' in da([2], [[4], [2], [2]], [[9], [4], [7]]), 'nesigură'); ok('un singur tip de resursă')
R = {'acordat': 'acordată', 'eroare: peste Need': 'eroare', 'așteaptă: peste Available': 'așteaptă, resurse', 'așteaptă: stare nesigură': 'așteaptă, starea'}
for _ in range(80):
    n, m = random.randint(1, 5), random.randint(1, 3); al = [[random.randint(0, 3) for _ in range(m)] for _ in range(n)]; mx = [[a + random.randint(0, 4) for a in r] for r in al]; av = [random.randint(0, 4) for _ in range(m)]
    i, r = random.randrange(n), [random.randint(0, 3) for _ in range(m)]; o = da(av, al, mx, [[i, *r]]); s = safe(av, al, mx)
    check(o[n] == ('stare nesigură' if s is None else 'stare sigură: ' + ' '.join(f'T{x}' for x in s)) and o[n + 1].split(': ')[1].startswith(R[request(av, al, mx, i, r)]), 'întâmplător', (av, al, mx, i, r, o))
ok('stări întâmplătoare, comparate cu a doua implementare'); check(run(inp='2 1 0 5 1 4 4', code=1)[1], 'greșit'); ok('Allocation peste Max este respinsă')
