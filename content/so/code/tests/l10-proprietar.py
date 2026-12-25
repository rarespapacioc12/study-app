from harness import *
for _ in range(30):
    o, _e = run()
    check(o.splitlines() == ['mutex, unlock din alt fir: refuzat (EPERM)', 'semafor, sem_post din alt fir: reușit', 'semafor pornit de la 1, după un sem_post în plus: 2'], 'ieșirea', o)
ok('mutexul are proprietar, semaforul nu')
