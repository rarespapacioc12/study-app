from harness import *
open('a.txt', 'w').write('unu\ndoi\n')
out, _ = run(inp='a.txt\nb.txt\n')
check(out == 'fisier sursa: fisier destinatie: copiere terminata\n' and open('b.txt').read() == 'unu\ndoi\n', 'copiere', out); ok('copiere')
check('exists' in run(inp='a.txt\nb.txt\n', code=1)[1] and open('b.txt').read() == 'unu\ndoi\n', 'există'); ok('destinația există: abandon')
check('No such file' in run(inp='x\ny\n', code=1)[1] and not os.path.exists('y'), 'lipsă'); ok('sursa nu există: abandon')
d = random.Random(2).randbytes(100_000); open('m', 'wb').write(d); run(inp='m\nn\n'); check(open('n', 'rb').read() == d, 'mare'); ok('fișier mare')
run(inp='', code=1); run(inp='a' * 5000 + '\n', code=1); ok('nume gol sau prea lung')
