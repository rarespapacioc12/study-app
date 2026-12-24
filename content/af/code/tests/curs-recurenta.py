from harness import *
from af import *

W = '1 2 5\n1 3 10\n1 4 1\n2 3 3\n3 4 2\n4 1 3\n4 2 20\n4 3 16\n'
same('4 8 0\n' + W, '0 5 10 1 inf 0 3 inf inf inf 0 2 3 20 16 0', 'D(0) = W')
same('4 8 2\n' + W, '0 5 8 1 inf 0 3 inf inf inf 0 2 3 8 11 0', 'D(2)')
same('4 8 4\n' + W, '0 5 8 1 8 0 3 5 5 10 0 2 3 8 11 0', 'D(4)')

random.seed(1)
k = 0
while k < 200:
    n = random.randint(1, 6); K = random.randint(0, n)
    es = rand_graph(n, random.randint(0, 14), directed=True, weights=(-3, 9))
    H = G(' '.join(map(str, range(1, n + 1))) + ' ' + ' '.join(f'{a}>{b}:{c}' for a, b, c in es), True)
    if negative_cycle(H): continue
    k += 1
    text = f'{n} {len(es)} {K}\n' + ''.join('%d %d %d\n' % e for e in es)
    # din definiție: minimul peste drumurile elementare cu vârfurile intermediare în {1..K}
    want = [min((cost(H, p) for p in simple_paths(H, a, b) if all(v <= K for v in p[1:-1])), default=inf) for a in H.V for b in H.V]
    check(run(text).split() == [str(v) for v in want], 'D(K)', text)
print('ok aleator')
