from harness import *
for _ in range(50): check(run()[0] == 'Copilul a primit: Salut\n', 'mesaj')
ok('stdout din părinte ajunge în stdin la copil')
