from harness import *
from af import *

same('8 9\n1 2\n2 3\n3 4\n4 1\n1 5\n5 6\n6 7\n7 5\n7 8\n', '4 1 2 3 4 7 8 5 6 7 1 5')
same('1 0\n', '0', 'un vârf')

def blocks(s):
    """Din definiție: mulțimi maximale cu cel puțin 2 vârfuri care induc un subgraf conex, fără punct critic."""
    out = []
    for k in range(len(s.V), 1, -1):
        for c in combinations(s.V, k):
            if any(set(c) <= set(b) for b in out): continue
            h = G('', False); h.V = list(c); h.E = [e for e in s.E if e[0] in c and e[1] in c]
            if len(components(h)) == 1 and not cut_vertices(h): out.append(c)
    return sorted(map(list, out))

random.seed(1)
for _ in range(200):
    n = random.randint(1, 7)
    es = rand_graph(n, random.randint(0, 10), connected=random.random() < .7)
    s = G(' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{x}-{y}' for x, y in es), False)
    inp = f'{n} {len(es)}\n' + ''.join(f'{x} {y}\n' for x, y in es)
    lines = run(inp).strip().split('\n')
    got = sorted(list(map(int, l.split())) for l in lines[1:])
    check(int(lines[0]) == len(got) and got == blocks(s), f'componente {got}', inp)
print('ok aleator')
