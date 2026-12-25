from harness import *
check(run(4000, 1000)[0] == 'suma 8002000, sarcini 7, frunze 4\n', '4000 de elemente, prag 1000')
def nr(b, e, p):
    if e - b < p: return 1, 1
    m = (b + e) // 2; x, y = nr(b, m, p), nr(m + 1, e, p); return 1 + x[0] + y[0], x[1] + y[1]
for n, p in ((1, 1), (1000, 1000), (1001, 1000), (5000, 1000), (50, 1), (777, 10)):
    a, f = nr(0, n - 1, p); check(run(n, p)[0] == f'suma {n*(n+1)//2}, sarcini {a}, frunze {f}\n', 'suma', (n, p))
run(code=1); run(5, 0, code=1)
ok('fork-join')
