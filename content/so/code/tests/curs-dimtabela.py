from harness import *
from so import *
check(run(32, 4096, 4)[0] == 'deplasament: 12 biți, număr de pagină: 20 biți\nintrări: 2^20 = 1048576\ntabela: 2^22 = 4194304 octeți = 1024 pagini\n', 'C9:39')
check('intrări: 2^8 = 256\ntabela: 2^9 = 512 octeți = 1 pagini' in run(20, 4096, 2)[0], '256 de pagini')
check('deplasament: 13 biți, număr de pagină: 23 biți\nintrări: 2^23 = 8388608\ntabela: 2^26 = 67108864 octeți = 8192' in run(36, 8192, 8)[0], '36 de biți')
check('intrări: 2^52' in run(64, 4096, 4)[0] and 'tabela: 2^54' in run(64, 4096, 4)[0], '64 de biți')
check('intrări: 2^22 = 4194304\ntabela: 2^26 = 67108864' in run(34, 4096, 16)[0], 'inversată, 16 GB')
for pag, d in ((4096, 12), (16384, 14), (2 ** 20, 20), (2 ** 24, 24), (2 ** 21, 21), (2 ** 22, 22), (2 ** 30, 30)):
    check(f'deplasament: {d} biți, număr de pagină: {32 - d} biți' in run(32, pag, 4)[0], pag)
run(code=1); run(32, 1000, 4, code=1); run(12, 4096, 4, code=1)
ok('dimensiunea tabelei')
