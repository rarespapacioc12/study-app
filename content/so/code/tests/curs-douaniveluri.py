from harness import *
from so import *
def cere(m, adr):
    o, _ = run(inp=f"{len(m)}\n" + ''.join(f'{p} {f}\n' for p, f in m.items()) + ' '.join(f'{a:x}' for a in adr) + '\n')
    got = ['page fault' if 'trap' in l else int(l.split('-> 0x')[1], 16) for l in o.strip().split('\n')[:-1]]
    check(got == [translate(a, 4096, m) for a in adr], 'traducere', o); return o
o = cere({0: 9, 1027: 5, 1048575: 12}, [0x00403A7F, 0x00000010, 0xFFFFF004, 0x00401000, 0x00C00000])
check(o == '''0x00403A7F: p1 = 1, p2 = 3, d = 0xA7F -> cadrul 5 -> 0x00005A7F
0x00000010: p1 = 0, p2 = 0, d = 0x010 -> cadrul 9 -> 0x00009010
0xFFFFF004: p1 = 1023, p2 = 1023, d = 0x004 -> cadrul 12 -> 0x0000C004
0x00401000: p1 = 1, p2 = 1, d = 0x000 -> trap (tabela interioară)
0x00C00000: p1 = 3, p2 = 0, d = 0x000 -> trap (tabela exterioară)
tabele: 1 + 3, 16384 octeți
''', 'exemplu', o)
M = {i: i + 100 for i in range(2048)} | {2 ** 20 - 1 - i: i + 5000 for i in range(256)}
check(cere(M, [0]).endswith('tabele: 1 + 3, 16384 octeți\n'), '8 MB jos, 1 MB sus')
for _ in range(30):
    m = {random.randrange(1 << 20): random.randrange(1 << 20) for _ in range(30)}
    cere(m, [random.choice([*m, random.randrange(1 << 20)]) << 12 | random.randrange(4096) for _ in range(20)])
run(inp='', code=1); run(inp='1 1048576 0', code=1)
ok('tabelă pe două niveluri, la fel ca so.py')
