from harness import *
from so import *
for n, k in ((1, 10), (2, 100000), (4, 20000), (16, 500)):
    check(run(n, k)[0] == f'contor = {n*k}\n', 'nicio incrementare pierdută', (n, k))
run(code=1); run(0, 5, code=1); run(17, 5, code=1)
ok('contor exact')
def inc(b):
    def cas(s, l):
        if s['v'] != l['t']: return b
        s['v'] += 1
    return [lambda s, l: l.update(t=s['v']), cas]
check(interleave([inc(0) + inc(2)] * 3, {'v': 0}, lambda s: s['v']) == {6}, 'mereu 6')
ok('toate intercalările dau rezultatul exact')
