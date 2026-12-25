from harness import *
open('comenzi.txt', 'w').write('echo Salut\necho Test\n'); o = run('comenzi.txt')[0]
check(re.fullmatch(r'Salut\nTimp de executie: \d\.\d{6} s\nCod de iesire: 0\n\nTest\nTimp de executie: \d\.\d{6} s\nCod de iesire: 0\n\n', o), 'exemplul', o); ok('exemplul')
open('ucide.py', 'w').write('import os; os.kill(os.getpid(), 9)\n'); open('cod.sh', 'w').write('exit 3\n'); open('mult.sh', 'w').write('seq 1 50000\n')
open('c', 'w').write('sleep 0.3\n\nfalse\nsh cod.sh\npython3 ucide.py\nnuexista abc\nsh mult.sh'); o, e = run('c')
t = [float(x) for x in re.findall(r'executie: ([\d.]+)', o)]; check(len(t) == 6 and 0.3 <= t[0] < 3, 'timpi', o[:300])
check(re.findall(r'(Cod|Semnal) de \w+: (\d+)', o) == [('Cod', '0'), ('Cod', '1'), ('Cod', '3'), ('Semnal', '9'), ('Cod', '127'), ('Cod', '0')], 'coduri', o[:600]); check('nuexista' in e, 'eroare exec', e)
check(''.join(f'{i}\n' for i in range(1, 50001)) in o, 'ieșire lungă'); ok('durată, coduri, semnal, comandă inexistentă, ieșire lungă')
check(not [f for f in os.listdir('/dev/shm') if f.startswith('time_')], 'obiect rămas'); run(code=1); run('lipsa', code=1); ok('erori, fără obiecte rămase')
