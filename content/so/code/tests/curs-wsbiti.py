from harness import *
from so import *
def model(iv, nb, s):
    out = []; n = 0
    for t in range(1, len(s) + 1):
        ex = working_set(s, t - 1, iv * nb); start = ((t - 1) // iv) * iv - iv * nb; ap = sorted(set(s[max(0, start):t])); d = ex != ap; n += d
        out.append(f't={t} exact {{' + ''.join(f' {x}' for x in ex) + ' } aproximat {' + ''.join(f' {x}' for x in ap) + ' }' + (' diferă' if d else ''))
    return out + [f'momente cu diferențe: {n} din {len(s)}'], n
W = refs('2 6 1 5 7 7 7 7 5 1 6 2 3 4 1 2 3 4 4 4 3 4 3 4 4 4 1 3 2 3 4 4 4 3 4 4 4')
for a in ((5, 2), (1, 10)):
    o, _ = run(*a, *W); m, n = model(*a, W); check(o.splitlines() == m, 'figura', o); print(a, n, *[x for x in m if 'diferă' in x], sep='\n')
ok('șirul din curs'); random.seed(13)
for _ in range(200):
    s = [random.randint(0, 9) for _ in range(random.randint(1, 40))]; a = random.randint(1, 6), random.randint(1, 5); o, _ = run(*a, *s); check(o.splitlines() == model(*a, s)[0], f'{a} {s}', o)
ok('200 de șiruri')
for bad in ([], [5, 2], [5, 20, 1], [5, 2, 64]): run(*bad, code=1)
ok('erori')
