from harness import *
for _ in range(20): check(run()[0] == ''.join(f'thread {i}: {i+1} apeluri\n' for i in range(4)) + 'main: 0 apeluri\n', 'copii separate')
ok('fiecare thread are copia lui')
