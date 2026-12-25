from harness import *
for _ in range(100):
    check(run('if')[0] == 'if: disponibile = -1\n', 'if greșește'); check(run('while')[0] == 'while: disponibile = 0\n', 'while este corect')
ok('if consumă o resursă inexistentă, while nu')
check(run(code=1)[1] and run('altceva', code=1)[1], 'argumente'); ok('argumente invalide')
