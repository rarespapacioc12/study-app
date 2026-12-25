from harness import *
o = run(4, 'PPPPCP')[0]
check(o == 'P in=1 out=0 ocupate=1\nP in=2 out=0 ocupate=2\nP in=3 out=0 ocupate=3\nP asteapta: plin\nC in=3 out=1 ocupate=2\nP in=0 out=1 ocupate=3\n', 'exemplul', o); ok('exemplul din enunț')
for n in (2, 5, 10): check(run(n, 'P' * 20)[0].count('ocupate') == n - 1, n)
check(run(4, 'C')[0] == 'C asteapta: gol\n', 'gol'); run(code=1); ok('încap dimensiune - 1 elemente')
