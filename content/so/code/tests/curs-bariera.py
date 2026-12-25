from harness import *
from so import *
check(run()[0] == '100 afisat in 1000 din 1000 de rulari\n', 'mereu 100')
ok('cu bariere se afișează mereu 100')
def test(s, l): return None if s['flag'] else False
def tipar(s, l): s['out'] = s['x']
def sx(s, l): s['x'] = 100
def sf(s, l): s['flag'] = 1
r = lambda t2: interleave([[test, tipar], t2], {'flag': 0, 'x': 0, 'out': -1}, lambda s: s['out'])
check(r([sx, sf]) == {100} and r([sf, sx]) == {0, 100}, 'efectul reordonării')
ok('cu scrierile inversate poate apărea 0')
