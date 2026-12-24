from harness import *
from af import *

# drumuri.out din materiale (1 2 4 5) este greșit: între 1 și 3 nu există drum în niciun sens
same('5 4\n1 2\n3 2\n2 4\n4 5\n', '3 2 4 5')
same('1 0\n', '1 1', 'un vârf')
same('2 0\n', '0', 'două vârfuri izolate')

random.seed(1)
sizes = Counter()
for _ in range(400):
    n = random.randint(1, 7)
    es = rand_graph(n, random.randint(0, 14), directed=True)
    if random.random() < .5: es = [(min(e), max(e)) for e in es]     # aciclic, cu arce multiple
    if es and random.random() < .3: es.append((es[0][0], es[0][0]))  # buclă
    s = ' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}>{y}' for x, y in es)
    r = {v: reach(s, v) for v in range(1, n + 1)}
    good = [u for u in r if all(v in r[u] or u in r[v] for v in r)]
    sizes[len(good)] += 1
    inp = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    check(list(map(int, run(inp).split())) == [len(good)] + good, f'așteptat {good}', inp)
check(len(sizes) >= 6, 'cazuri prea asemănătoare')
print('ok aleator')
