from harness import *
for n in (0, 1, 10, 100, 100000): check(run(n)[0] == f'sum = {n*(n+1)//2}\n', 'suma', n)
run(code=1); run(-3, code=1)
ok('suma 1..n într-un thread')
