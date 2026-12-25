from harness import *
check(run('fara')[0] == 'L:0-3 M:3-7 L:7-8 H:8-10 L:10-11\n', 'fără moștenire', run('fara')[0])
check(run('mostenire')[0] == 'L:0-4 H:4-6 M:6-10 L:10-11\n', 'cu moștenire', run('mostenire')[0])
ok('cele două planificări'); check(run(code=1)[1], 'argumente'); ok('argumente invalide')
