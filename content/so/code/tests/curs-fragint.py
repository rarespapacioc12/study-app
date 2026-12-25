from harness import *
from so import *
check(run(2048, 72766)[0] == 'pagini pline: 35, rest: 1086\ncadre: 36, fragmentare internă: 962\ntabela: 144 octeți, fragmentare medie: 1024\n', 'C9:28')
check('cadre: 5, fragmentare internă: 480' in run(4096, 20000)[0], '20000')
check('cadre: 2, fragmentare internă: 0' in run(4096, 8192)[0] and 'cadre: 3, fragmentare internă: 4095' in run(4096, 8193)[0], 'margini')
for p, tab, med in ((512, 16384, 256), (4096, 2048, 2048), (65536, 128, 32768)):
    check(f'tabela: {tab} octeți, fragmentare medie: {med}\n' in run(p, 1 << 20, 8)[0], p)
for _ in range(50):
    p, s = 2 ** random.randint(9, 14), random.randint(1, 10 ** 6)
    check(f'cadre: {ceil(s / p)}, fragmentare internă: {internal(s, p)}\n' in run(p, s)[0], (p, s))
run(code=1); run(0, 5, code=1)
ok('fragmentare internă')
