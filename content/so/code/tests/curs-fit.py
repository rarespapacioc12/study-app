from harness import *
from so import *
def cere(h, r, how):
    o, _ = run(how, inp=f"{len(h)} {' '.join(map(str, h))}\n{' '.join(map(str, r))}\n")
    L = o.strip().split('\n'); unde, ramase = fit(h, r, how)
    got = [None if 'așteaptă' in l else int(re.search(r'golul (\d+)', l)[1]) - 1 for l in L[:-1]]
    check(got == unde and [int(x) for x in L[-1].split()[1:]] == ramase, how, (h, r, o, unde, ramase))
    return o
H, R = [100, 500, 200, 300, 600], [212, 417, 112, 426]
check(cere(H, R, 'first') == '212 -> golul 2, rămân 288\n417 -> golul 5, rămân 183\n112 -> golul 2, rămân 176\n426 -> așteaptă (fragmentare externă)\ngoluri: 100 176 200 300 183\n', 'first')
check('goluri: 100 83 88 88 174' in cere(H, R, 'best'), 'best')
o = cere(H, R, 'worst'); check('426 -> așteaptă' in o and 'goluri: 100 83 200 300 276' in o, 'worst')
check('așteaptă' not in cere([1300, 1200], [1000, 1100, 250], 'first') and '250 -> așteaptă (fr' in cere([1300, 1200], [1000, 1100, 250], 'best'), 'best pierde')
check(cere([10, 20], [50], 'first').startswith('50 -> așteaptă\n'), 'memorie insuficientă')
for _ in range(60):
    h = [random.randint(1, 60) for _ in range(random.randint(1, 8))]; r = [random.randint(1, 40) for _ in range(8)]
    for how in ('first', 'best', 'worst'): cere(h, r, how)
run(code=1); run('altul', code=1); run('first', inp='3 1 2', code=1)
ok('first, best, worst la fel ca so.py')
