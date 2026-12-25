from harness import *
o = run('admitted', 'dispatch', 'wait', 'completion', 'dispatch', 'interrupt', 'dispatch', 'exit')[0]
check(re.findall(r'-> (\w+)', o) == 'ready running waiting ready running ready running terminated'.split(), 'drum', o); ok('un drum complet')
for d, bad in [((), 'dispatch'), (('admitted',), 'wait'), (('admitted', 'dispatch', 'wait'), 'dispatch'), (('admitted', 'dispatch', 'exit'), 'admitted')]:
    check(f'{bad}: imposibil din' in run(*d, bad, code=1)[0], bad)
ok('tranziții imposibile')
