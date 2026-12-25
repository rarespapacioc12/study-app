from harness import *
from so import *
import resource
P = resource.getpagesize()
for n in (1, P, P + 1, 72766):
    o, _ = run(n); check(f'pagina: {P} octeți\n{n} octeți: {ceil(n / P)} pagini, fragmentare internă {internal(n, P)}\n' in o, n, o)
    a, p, d = map(int, re.search(r'&x = (\d+): p = (\d+), d = (\d+)', o).groups()); check((p, d) == split(a, P), 'adresa', o)
run(code=1); run(0, code=1)
ok('getpagesize')
