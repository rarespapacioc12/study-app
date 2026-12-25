from harness import *
check(run('0.25', 2, 4)[0] == 'S=0.25 N=2 speedup<=1.600\nS=0.25 N=4 speedup<=2.286\nlimita: 4.000\n', 'exemplul din curs')
check([re.search('<=(.*)', run(s, 16)[0])[1] for s in ('0.05', '0.1', '0.5')] == ['9.143', '6.400', '1.882'], 'graficul din curs, N=16')
run(code=1); run('0', 2, code=1); run('0.5', 0, code=1)
ok('legea lui Amdahl')
