from harness import *
def txt(M): return f'{len(M)} {len(M[0])}\n' + '\n'.join(' '.join(map(str, r)) for r in M) + '\n'
def inmultire(A, B): return [[sum(a * b for a, b in zip(r, c)) for c in zip(*B)] for r in A]
def proba(A, B):
    o, _ = run(inp=txt(A) + txt(B)); check([[int(x) for x in r.split()] for r in o.splitlines()] == inmultire(A, B), 'produs', o)
o, _ = run(inp='2 3\n1 2 3\n4 5 6\n3 2\n7 8\n9 10\n11 12\n'); check(o == '58 64\n139 154\n', 'exemplul din enunț', o)
random.seed(1)
for m, p, n in [(1, 1, 1), (1, 5, 1), (5, 1, 5), (4, 3, 7), (30, 30, 30)] * 3:
    proba([[random.randint(-9, 9) for _ in range(p)] for _ in range(m)], [[random.randint(-9, 9) for _ in range(n)] for _ in range(p)])
check('incompatibile' in run(inp='1 2\n1 2\n1 1\n1\n', code=1)[1], 'dimensiuni'); run(inp='2 2\n1', code=1); run(inp='', code=1)
ok('produsul matricelor, un thread pe element')
