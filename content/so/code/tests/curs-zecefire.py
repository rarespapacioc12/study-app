from harness import *
for n in (0, 7, 10, 100, 1234567):
    o, _ = run(n); check(o.endswith(f'total = {n*(n+1)//2}\n') and o.count('thread') == 10, 'total', o)
check('thread 0: 1..10 suma 55\n' in run(100)[0] and 'thread 9: 91..100 suma 955\n' in run(100)[0], 'bucățile pentru 100')
run(code=1); run(-1, code=1)
ok('zece thread-uri, fiecare cu bucata lui')
