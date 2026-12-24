from harness import *
from af import *

same('7 10 5\n2 1 7\n3 2 2\n4 2 4\n5 2 1\n5 4 2\n6 2 4\n6 4 8\n6 5 8\n7 3 5\n7 6 8\n', '-16')

random.seed(1)
for _ in range(110):
    n, a = random.randint(1, 5), random.randint(0, 6)
    es = rand_graph(n, random.randint(0, 7), weights=(0, 9))
    # toate rețelele posibile: arbori cu drumuri existente sau noi (cost a, nou = 1)
    toate = [(x, y, c, 0) for x, y, c in es] + [(x, y, a, 1) for x in range(1, n + 1) for y in range(x + 1, n + 1)]
    V = ' '.join(map(str, range(1, n + 1))) + ' '
    arb = [t for t in combinations(toate, n - 1) if len(components(G(V + ' '.join(f'{x}-{y}' for x, y, *_ in t), False))) == 1]
    t = min(arb, key=lambda t: (sum(e[2] for e in t), sum(e[3] for e in t)))   # cost minim, apoi cât mai puține drumuri noi
    exp = sum(e[2] for e in t) - (sum(c for *_, c in es) - sum(e[2] for e in t if not e[3]))
    inp = f'{n} {len(es)} {a}\n' + ''.join(f'{x} {y} {c}\n' for x, y, c in es)
    check(run(inp).split() == [str(exp)], f'total {exp}', inp)
print('ok aleator')
