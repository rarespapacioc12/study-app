from harness import *
for c, a in [(0, 0), (3, 3), (255, 255), (256, 0), (-1, 255)]: check(run('cod', c)[0] == f'copilul s-a terminat cu codul {a}\n', c)
ok('codul de ieșire, modulo 256')
for s in (2, 9, 11, 15): check(f'semnalul {s} (' in run('semnal', s)[0], s)
check('codul 100' in run('semnal', 17)[0], 'SIGCHLD e ignorat implicit'); run(code=1); run('altceva', 1, code=1); ok('terminare prin semnal')
