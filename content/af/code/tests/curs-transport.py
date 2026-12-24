from harness import *
from af import *

same('2 3\n5 7\n3 5 4\n2 4 7\n6 3 1\n', '27 3 2 0 0 3 4', 'exemplul din PDF')
same('1 1\n2\n3\n1\n', 'imposibil', 'ofertă insuficientă')
def cel_mai_bun(of, ce, c):
    @__import__('functools').lru_cache(None)
    def go(j, of):
        if j == len(ce): return 0
        return min((sum(k * c[i][j] for i, k in enumerate(q)) + go(j + 1, tuple(a - b for a, b in zip(of, q)))
                    for q in product(*(range(min(a, ce[j]) + 1) for a in of)) if sum(q) == ce[j]), default=inf)
    return go(0, tuple(of))
random.seed(1)
for _ in range(150):
    d, q = random.randint(1, 3), random.randint(1, 3); of = [random.randint(0, 5) for _ in range(d)]; ce = [random.randint(0, 4) for _ in range(q)]
    c = [[random.randint(0, 9) for _ in range(q)] for _ in range(d)]; b = cel_mai_bun(of, ce, c)
    text = f'{d} {q}\n' + '\n'.join(' '.join(map(str, l)) for l in [of, ce, *c]) + '\n'; o = run(text).split()
    if b == inf: check(o == ['imposibil'], 'imposibil', text); continue
    x = [[int(o[1 + i * q + j]) for j in range(q)] for i in range(d)]
    check(int(o[0]) == b == sum(x[i][j] * c[i][j] for i in range(d) for j in range(q)) and all(sum(l) <= a for l, a in zip(x, of)) and [sum(l) for l in zip(*x)] == ce, 'plan', text)
print('ok aleator')
