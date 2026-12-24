from harness import *
from af import *

same('3 3 1 3 3\n1 2 3\n2 3 -2\n1 3 2\n', '1 2 3  1 3')

random.seed(1)
done = schimbat = 0
while done < 150:
    n = random.randint(2, 6)
    es = [(a, b, c) for a, b, c in rand_graph(n, random.randint(1, 12), directed=True, weights=(-5, 9)) if a < b]   # fără circuite
    s = G(' '.join([str(v) for v in range(1, n + 1)] + ['%d>%d:%d' % e for e in es]), True)
    ps = simple_paths(s, 1, n)
    if not ps: continue
    done += 1; K = 6
    l = [list(map(int, x.split())) for x in run(f'{n} {len(es)} 1 {n} {K}\n' + ''.join('%d %d %d\n' % e for e in es)).strip().split('\n')]
    new = lambda p: cost(s, p) + K * (len(p) - 1)
    check(l[0] in ps and cost(s, l[0]) == min(cost(s, p) for p in ps), 'drumul inițial', es)
    check(l[1] in ps and new(l[1]) == min(map(new, ps)), 'drumul după adunare', es)
    schimbat += cost(s, l[1]) > cost(s, l[0])
check(schimbat > 0, 'adunarea unei constante schimbă uneori drumul')
print('ok aleator')
