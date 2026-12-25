from harness import *
for n in (1, 30, 30, 200):
    o, _ = run(n); l = o.splitlines()
    coduri = sorted(int(x.split()[-1]) for x in l if x.startswith('copilul'))
    check(coduri == sorted(i % 7 for i in range(n)), f'toți cei {n} copii, cu codurile lor', o)
    m = re.search(r'eliberati: (\d+), handler rulat de (\d+) ori', o)
    check(int(m[1]) == n and 1 <= int(m[2]) <= n and l[-1] == 'niciun zombie', 'niciun zombie', o)
check('eliberati: 30' in run()[0], 'implicit 30')
for a in ('0', 'x', '5000'): check('utilizare' in run(a, code=1)[1], 'argument greșit')
ok('toți copiii sunt eliberați, oricâte semnale se contopesc')
