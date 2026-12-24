from harness import *
from af import *
def text(n, es, *extra):
    return ' '.join(map(str, [n, len(es), *extra])) + '\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es)
def G_(n, es): return ' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}-{y}:{c}' for x, y, c in es)
G10 = [(4,7,1),(2,8,4),(6,10,5),(2,6,7),(5,9,10),(1,3,11),(6,8,12),(1,4,15),(4,6,20),(1,2,22),(2,3,23),(5,10,24),(6,7,35),(9,10,40)]

o = run(text(10, G10)).strip().split('\n')
check(o[-1] == '97' and len(o) == 13, 'cost și număr de muchii parcurse')
# stările din curs: după (1,4), după (4,6), după (1,2), la final
check(o[7] == '1 4 DA tata 3 8 7 7 9 10 0 10 0 0 h 0 0 1 0 0 0 2 1 1 2', 'după (1,4): ' + o[7])
check(o[8] == '4 6 DA tata 3 8 7 7 9 10 10 10 0 0 h 0 0 1 0 0 0 2 1 1 3', 'după (4,6): ' + o[8])
check(o[9] == '1 2 NU tata 10 10 10 7 9 10 10 10 0 0 h 0 0 1 0 0 0 2 1 1 3', 'după (1,2): ' + o[9])
check(o[11] == '5 10 DA tata 10 10 10 7 9 10 10 10 10 0 h 0 0 1 0 0 0 2 1 1 3', 'final: ' + o[11])
print('ok exemplu')

random.seed(1)
for _ in range(150):
    n = random.randint(1, 6)
    es = rand_graph(n, random.randint(0, 9), weights=(-5, 9), connected=True)
    t = text(n, es); L = run(t).strip().split('\n')
    check(int(L[-1]) == mst_cost(G(G_(n, es), False)), 'cost', t); ales = []
    for l in L[:-1]:
        p = l.split(); tata = [0] + list(map(int, p[4:4 + n]))
        if p[2] == 'DA': ales.append((int(p[0]), int(p[1]), 0))
        def rad(u): return u if tata[u] == 0 else rad(tata[u])
        R = [rad(i) for i in range(1, n + 1)]
        check(sorted(sorted(i + 1 for i in range(n) if R[i] == q) for q in set(R)) == sorted(components(G(G_(n, ales), False))), 'pădurea', t)
print('ok aleator')
