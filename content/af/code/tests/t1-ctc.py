from harness import *
from af import *

same('8 12\n1 2\n2 6\n6 7\n7 6\n3 1\n3 4\n2 3\n4 5\n5 4\n6 5\n5 8\n8 7\n', '2 1 3 2 6 7 8 5 4')

def comps(out):
    lines = [l for l in out.strip().split('\n')]
    c = [list(map(int, l.split())) for l in lines[1:]]
    check(int(lines[0]) == len(c), 'număr de componente')
    return c
def text(n, es): return f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)

# graful din curs, slide-ul 6, cu arcele în ordine crescătoare
C = sorted([(10,1),(1,11),(11,2),(2,11),(1,7),(7,4),(4,1),(7,5),(7,8),(5,6),(6,5),(6,3),(3,8),(3,9),(9,8),(8,6)])
check([sorted(c) for c in comps(run(text(11, C)))] == [[10], [1, 4, 7], [2, 11], [3, 5, 6, 8, 9]], 'graful din curs')
print('ok graful din curs')

random.seed(1)
for _ in range(250):
    n = random.randint(1, 7)
    es = rand_graph(n, random.randint(0, 14), directed=True)
    s = ' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}>{y}' for x, y in es)
    c = comps(run(text(n, es)))
    check(sorted(map(sorted, c)) == sorted(scc(G(s, True))), 'componente', text(n, es))
    where = {v: i for i, x in enumerate(c) for v in x}
    check(all(where[x] <= where[y] for x, y in es), 'ordinea topologică a componentelor', text(n, es))
print('ok aleator')
