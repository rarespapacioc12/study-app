from harness import *
o, _ = run(24)
check(re.fullmatch(r'24: 24 12 6 3 10 5 16 8 4 2 1\.\nChild \d+ finished\n', o), 'exemplul', o); ok('exemplul 24')
check(run(1)[0].startswith('1: 1.\n'), 'n = 1'); ok('n = 1')
o = run(27)[0]; v = o.split('\n')[0][4:-1].split(); check(len(v) == 112 and max(map(int, v)) == 9232, '27', o); ok('n = 27: 112 termeni, maxim 9232')
for bad in [(), ('0',), ('-5',), ('abc',), ('12x',), ('99999999999999999999999',), (1, 2)]: check('utilizare' in run(*bad, code=1)[1], 'eroare', bad)
ok('argumente greșite')
check('depasire' in run(18446744073709551615, code=1)[0], 'depășire'); ok('depășire semnalată')
