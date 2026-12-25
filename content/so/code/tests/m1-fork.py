from harness import *
f = lambda n: 1 if n <= 0 else f(n - 1) + f(n - 2)
z = lambda n: int(n == 0) if n <= 0 else z(n - 1) + z(n - 2)
for n in range(0, 9): check(run(n)[0] == f'{f(n)} procese, {z(n)} cu n = 0, {f(n) - z(n)} cu n = -1\n', n, run(n)[0])
for _ in range(10): check(run()[0] == '13 procese, 8 cu n = 0, 5 cu n = -1\n', 'n = 5')
ok('n = 5: 13 procese; recurența pentru n = 0..8')
