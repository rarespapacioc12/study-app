from harness import *
for n in (1, 2, 30, 100):
    o, _ = run(n)
    check(o == f'un waitpid: {n} copii, handler rulat de 1 ori, eliberati 1, ramasi zombie {n-1}\n'
               f'bucla WNOHANG: {n} copii, handler rulat de 1 ori, eliberati {n}, ramasi zombie 0\n', f'n={n}', o)
run(0, code=1)
ok('un singur semnal pentru toți copiii; doar bucla îi eliberează pe toți')
