from harness import *
from so import *
for k in (1, 7, 64):
    o, _ = run(k); l = o.splitlines()
    c = [int(re.search(r', (\d+) page', x).group(1)) for x in l[:2]]
    check('citește 64 pagini' in l[0] and c[0] <= 1, 'citirea nu copiază', o); check(k <= c[1] <= k + 2, 'câte o copie pe pagină modificată', o)
    ac, vc = re.search(r'adresa (\S+), valoarea (.)', l[2]).groups(); ap, vp = re.search(r'adresa (\S+), valoarea (.)', l[3]).groups()
    check(ac == ap and vc == 'C' and vp == 'P', 'aceeași adresă, valori diferite', o)
ok('copy-on-write la fiecare pagină modificată')
o, _ = run(0); check('valoarea C' not in o, 'fără modificări', o); ok('fără modificări')
for bad in ([], [65], ['a']): run(*bad, code=1)
ok('argumente greșite')
