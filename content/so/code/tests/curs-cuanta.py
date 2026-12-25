from harness import *
from so import *
def f(*b):
    out, _ = run(*b); s = ' '.join(f'P{i}:{x}' for i, x in enumerate(b))
    want = ''.join(f'q={q} turnaround {avg(s, rr(s, q), "turnaround"):.2f} schimbari {len(rr(s, q, False)) - 1}\n' for q in range(1, max(b) + 1))
    check(out == want, f'{b}', out + want); return out
check([l.split()[2] for l in f(6, 3, 1, 7).splitlines()] == '11.00 11.50 10.75 11.50 12.25 10.50 10.50'.split(), 'C5:24')
L = f(10).splitlines(); check(L[0].endswith(' 9') and L[5].endswith(' 1') and L[9].endswith(' 0'), 'C5:23', L)
random.seed(3)
for _ in range(30): f(*[random.choice([1, 2, 4, 5, 8]) for _ in range(random.randint(1, 6))])
run(code=1); run(3, 0, code=1)
ok('turnaround în funcție de cuantă: figurile C5:23, C5:24 și seturi aleatoare')
