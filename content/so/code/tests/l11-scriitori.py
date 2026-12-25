from harness import *
for m, k, r in [(4, 2, 1000), (1, 1, 100), (20, 5, 300), (50, 20, 50)] * 8:
    o, _e = run(m, k, r)
    check(o.splitlines() == ['scriitorul a intrat', 'cititorul a intrat', f'a = {k * r}, b = {k * r}, nepotriviri = 0'], 'ieșirea', o)
ok('scriitorul care așteaptă intră înaintea cititorului nou; accesul este exclusiv')
check(run(0, code=1)[1], 'argumente'); ok('argumente invalide')
