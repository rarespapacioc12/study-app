from harness import *
from so import *
def model(m, s, d, n, dim, ab):
    def mv(x):
        x = list(x)
        for i in range(n): x[d + i] = x[s + i]
        return ''.join(x)
    x = list(m); f = False
    for i in range(n):
        if ab in ((s + i) // dim, (d + i) // dim): f = True; break
        x[d + i] = x[s + i]
    return mv(m), mv(x) if f else ''.join(x), f
o, _ = run('ABCDEFGH', 1, 0, 6, 4, 1)
check('la page fault:  BCDDEFGH' in o and 'corect:         BCDEFGGH' in o and 'repornire:      CDDEFGGH  GREȘIT' in o, 'exemplul', o); ok('exemplul din enunț')
random.seed(1); bad = 0
for _ in range(200):
    n = random.randint(1, 8); a = (random.randint(0, 12 - n), random.randint(0, 12 - n), n, 4, random.randint(0, 3))
    o, _ = run('ABCDEFGHIJKL', *a); c, r, f = model('ABCDEFGHIJKL', *a); bad += c != r
    l = o.splitlines(); check(f'corect:         {c}' in l and l[-1] == f'cu verificare:  {c}', 'corect', o); check(f'repornire:      {r}' + ('  GREȘIT' if c != r else '') in l, 'repornire', o); check(('la page fault' in o) == f, 'page fault', o)
check(bad > 0, 'există cazuri greșite'); ok('200 de cazuri aleatoare')
run('ABC', 0, 1, 3, 4, 0, code=1); run(code=1); ok('erori')
