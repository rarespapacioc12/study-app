from harness import *
from so import *
def cere(pag, tab, adr):
    o, _ = run(inp=f"{pag} {len(tab)} {' '.join('-1' if f is None else str(f) for f in tab)}\n{' '.join(map(str, adr))}\n")
    got = ['page fault' if 'trap' in l else int(l.split('-> ')[1]) for l in o.strip().split('\n')]
    check(got == [translate(a, pag, tab) for a in adr], 'traducere', o)
    return o, got
check(cere(4, [5, 6, 1, 2], [0, 3, 4, 13])[1] == [20, 23, 24, 9], 'C9:27')
check(cere(4, [5, 6, 1, 2], [13])[0] == '13: p = 3, d = 1, cadrul 2 -> 9\n', 'format')
cere(4, [5, 6, 1, 2], range(20))
check(cere(1024, [3, 7, None, 1, 4], [500, 1024, 2100, 3171, 5119, 5120])[1] == [3572, 7168, 'page fault', 1123, 5119, 'page fault'], 'date noi')
check(cere(2048, [2, 3, 4, 7, 8, 9, None, None], [0, 10467, 10468, 12287, 12288, 16383])[1] == [4096, 18659, 18660, 20479, 'page fault', 'page fault'], 'C9:36')
for _ in range(60):
    pag = 2 ** random.randint(1, 13); t = [random.choice([None, random.randrange(500)]) for _ in range(random.randint(1, 30))]
    cere(pag, t, [random.randrange(pag * (len(t) + 2)) for _ in range(20)])
run(inp='3 1 0 1', code=1); run(inp='4 3 1', code=1)
ok('tabelă pe un nivel, la fel ca so.py')
