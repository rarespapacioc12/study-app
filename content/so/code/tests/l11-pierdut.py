from harness import *
for _ in range(20):
    o, _e = run()
    check(o.splitlines() == ['semafor: post înainte de wait, wait trece', 'cond fără variabilă de stare: semnalul s-a pierdut', 'cond cu ready: nu mai așteaptă'], 'ieșirea', o)
ok('semnalul se pierde, sem_post nu')
