from harness import *
for p, k in [(4, 100), (1, 1), (10, 300), (30, 20)] * 4: check(run(p, k)[0] == f'contor = {p * k}\n', 'ieșirea')
ok('procesele găsesc semaforul după nume'); check(not [f for f in os.listdir('/dev/shm') if 'so_sem' in f], 'sem_unlink'); ok('numele este șters')
check(run(0, code=1)[1], 'argumente'); ok('argumente invalide')
