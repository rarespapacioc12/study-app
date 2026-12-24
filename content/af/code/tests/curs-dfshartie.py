from harness import *
from af import *

same('6 8\nu v w x y z\nu v\nu x\nv y\ny x\nx v\nw y\nw z\nz z\n', 'u 1 8 -  v 2 7 u  w 9 12 -  x 4 5 y  y 3 6 v  z 10 11 w  x v inapoi  y x arbore  v y arbore  u v arbore  u x inainte  w y transversal  z z inapoi  w z arbore', 'slide 34')
o = run('8 14\ns t z y x w v u\ns z\ns w\nz y\nz w\ny x\nx z\nw x\nt v\nt u\nv w\nv s\nu v\nu t\n'.replace('8 14', '8 13'))
l = [r.split() for r in o.strip().split('\n')]
check({r[0]: (int(r[1]), int(r[2])) for r in l[:8]} == dict(s=(1, 10), z=(2, 9), y=(3, 6), x=(4, 5), w=(7, 8), t=(11, 16), v=(12, 13), u=(14, 15)), 'timpi slide 42', o)
check({r[0] + r[1]: r[2][:3] for r in l[8:]} == dict(sz='arb', sw='ina', zy='arb', zw='arb', yx='arb', xz='ina', wx='tra', tv='arb', tu='arb', vw='tra', vs='tra', uv='tra', ut='ina'), 'tipuri slide 42', o)
check(['s', 'w', 'inainte'] in l and ['x', 'z', 'inapoi'] in l and ['u', 't', 'inapoi'] in l, 'F și B', o)
print('ok slide 42')

random.seed(1)
for _ in range(200):
    n = random.randint(1, 7); es = sorted(rand_graph(n, random.randint(0, 14), directed=True) + [(v, v) for v in range(1, n + 1) if random.random() < .1])
    text = f'{n} {len(es)}\n' + ' '.join(map(str, range(1, n + 1))) + '\n' + ''.join(f'{x} {y}\n' for x, y in es)
    h = G(' '.join([*map(str, range(1, n + 1)), *(f'{x}>{y}' for x, y in es)]), True); _, a, b, p = dfs(h)
    l = [r.split() for r in run(text).strip().split('\n')]
    check(l[:n] == [[str(v), str(a[v]), str(b[v]), str(p[v] or '-')] for v in h.V], 'timpi', text)
    name = {'arbore': 'arbore', 'înapoi': 'inapoi', 'înainte': 'inainte', 'traversare': 'transversal'}
    check(sorted(l[n:]) == sorted([str(u), str(v), name[t]] for (u, v), t in arc_types(h).items()), 'tipuri de arce', text)
print('ok aleator')
