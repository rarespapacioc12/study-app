from harness import *
def perechi(o): return [tuple(map(int, re.findall(r'\d+', l))) for l in o.splitlines()]
for n in (1, 4, 10):
    p = perechi(run('evantai', n)[0]); r = p[-1][0]
    check(len(p) == n + 1 and all(x[1] == r for x in p[:-1]), 'evantai', p)
    p = perechi(run('lant', n)[0])
    check(len(p) == n + 1 and all(p[i][1] == p[i + 1][0] for i in range(n)), 'lanț', p)
run(code=1); run('lant', 0, code=1); ok('evantai și lanț cu 1, 4 și 10 copii')
