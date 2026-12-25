from harness import *
for _ in range(60): check(run()[0].split('\n')[:-1] == [f'resursa merge la t = {t}' for t in (3, 5, 8)], 'exemplul')
ok('exemplul 8, 3, 5')
for _ in range(60):
    t = [random.randint(1, 30) for _ in range(random.randint(1, 20))]
    check(run(*t)[0].splitlines() == [f'resursa merge la t = {x}' for x in sorted(t)], 'cel mai scurt timp întâi', t)
ok('timpi întâmplători')
