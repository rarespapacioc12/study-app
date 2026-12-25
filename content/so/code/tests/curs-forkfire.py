from harness import *
for k in (0, 1, 5, 20): check(run(k)[0] == f'fire in parinte: {k+1}, fire in copil: 1\n', 'numărul de fire', k)
run(code=1)
ok('fork copiază doar thread-ul apelant')
