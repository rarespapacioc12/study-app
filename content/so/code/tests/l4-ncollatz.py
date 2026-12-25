from harness import *
def seq(n):
    r = [n]
    while n != 1: n = n // 2 if n % 2 == 0 else 3 * n + 1; r.append(n)
    return r
def verifica(nums):
    o = run(*nums)[0]; l = o.splitlines(); p = l[0].split()[-1]
    check(l[0].startswith('Starting parent ') and o.count('Starting parent') == 1, 'o singură linie de start', o)
    check(sorted(x for x in l if ':' in x) == sorted(f'{n}: ' + ' '.join(map(str, seq(n))) + '.' for n in nums), 'șiruri', o)
    d = [re.fullmatch(r'Done Parent (\d+) Me (\d+)', x) for x in l if x.startswith('Done')]
    check(len(d) == len(nums) + 1 and all(d), 'linii Done', o)
    check(all(m[1] == p for m in d[:-1]) and d[-1][2] == p and l[-1].startswith('Done') and len({m[2] for m in d}) == len(d), 'părintele ultimul', o)
for _ in range(20): verifica([9, 16, 25, 36])
ok('exemplul, de 20 de ori')
verifica([1]); verifica(list(range(1, 60))); ok('un număr și 59 de numere')
run(code=1); run(5, 'x', code=1); run(0, code=1); ok('argumente greșite')
