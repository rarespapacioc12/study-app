from harness import *
open('f', 'w').write('0123456789'); open('g', 'w').close()
v = lambda *a: [int(x) for x in re.findall(r'intors (-?\d+)', run(*a)[0])]
check(v('f', 4) == [4, 4, 2, 0], '10 octeți cu buffer 4'); ok('4, 4, 2, 0')
check(v('f', 5) == [5, 5, 0] and v('f', 100) == [10, 0] and v('g', 4) == [0], 'limite'); ok('multiplu exact, buffer mare, fișier gol')
run('nimic', 4, code=1); run('f', 0, code=1); run('.', 4, code=1); ok('erori')
