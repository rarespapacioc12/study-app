from harness import *
from so import *
def cere(pag, k, adr):
    o, _ = run(inp=f"{pag} {k}\n{' '.join(map(str, adr))}\n"); h = fifo([a // pag for a in adr], k); m = faults(h)
    check(re.findall(r'(hit|miss)\n', o) == ['miss' if x[2] else 'hit' for x in h], 'hit/miss', o)
    check(o.endswith(f'hit: {len(adr) - m} din {len(adr)}, accesuri la memorie: {len(adr) + m}\n'), 'total', o); return o
o = cere(1024, 2, [100, 200, 1500, 300, 2100, 400, 2200, 1100, 1200, 2300])
check('hit: 4 din 10, accesuri la memorie: 16' in o, 'exemplu', o)
for _ in range(60): cere(256, random.randint(1, 5), [random.randrange(2000) for _ in range(30)])
run(inp='', code=1); run(inp='4 2', code=1)
ok('TLB cu înlocuire FIFO')
