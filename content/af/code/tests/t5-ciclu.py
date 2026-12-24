from harness import *
from af import *

same('4 5\n1 2 1\n2 3 1\n1 3 1\n3 4 2\n4 1 3\n', '1.75')
same('1 1\n1 1 -7\n', '-7.00', 'buclă')

random.seed(1)
k = 0
while k < 150:
    n = random.randint(2, 6)
    es = rand_graph(n, random.randint(2, 14), directed=True, weights=(-9, 20))
    w = {(x, y): c for x, y, c in es}
    cyc = [Fraction(sum(w[e] for e in es2), r) for r in range(2, n + 1) for p in permutations(range(1, n + 1), r) if p[0] == min(p)
           for es2 in [list(zip(p, p[1:] + p[:1]))] if all(e in w for e in es2)]
    if not cyc: continue   # se garantează un circuit
    k += 1
    text = f'{n} {len(es)}\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es)
    check(abs(float(run(text)) - float(min(cyc))) < 0.00501, 'cost mediu', text)
print('ok aleator')
