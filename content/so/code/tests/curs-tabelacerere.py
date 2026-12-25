from harness import *
from so import *
T = {0: 4, 2: 6, 5: 9}
o, _ = run(100, 8200, 4100, 4200, 20480)
exp = []; free = [7, 8, 10]
for a in (100, 8200, 4100, 4200, 20480):
    r = translate(a, 4096, T); f = r == 'page fault'
    if f: T[a // 4096] = free.pop(0); r = translate(a, 4096, T)
    exp.append(f'{a}: pagina {a // 4096}, deplasament {a % 4096}, cadrul {T[a // 4096]}, adresa fizică {r}' + (', page fault' if f else ''))
check(o.splitlines() == exp, 'traducere', o); check(o.count('page fault') == 1, 'un singur page fault'); ok('traduceri și page fault')
_, e = run(32768, code=1); check('invalidă' in e, 'referință invalidă'); run(4096, 12288, 16384, 24576, code=1); run(code=1); run('x', code=1); ok('erori')
