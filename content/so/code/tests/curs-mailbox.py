from harness import *
for n in [0, 1, 1, 1, 2, 5000, 100000]:
    o = run(n)[0]; m = re.findall(r'P(\d) a primit (\d+)', o); check(sorted(x[0] for x in m) == ['2', '3'] and sum(int(x[1]) for x in m) == n, n, o)
ok('fiecare mesaj ajunge la exact un proces')
