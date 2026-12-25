from harness import *
from so import *
pg = [4096, 65536, 4194304]
for size in (100000, 1, 4194304, 10**9):
    o, _ = run(32, 4, size, *pg); check(o.splitlines() == [f'pagina {p}: tabela {2**32 // p} intrări, {2**34 // p} octeți; procesul {ceil(size / p)} pagini, fragmentare internă {internal(size, p)} octeți' for p in pg], str(size), o)
    if size == 100000: print(o)
ok('tabela și fragmentarea')
for bad in ([], [32, 4, 100, 3000], [60, 4, 100, 4096]): run(*bad, code=1)
ok('erori')
