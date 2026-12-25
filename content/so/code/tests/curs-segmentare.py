from harness import *
from so import *
T = '2\n0 2 400000 10000\n1 3 8000000 2000\n'
o, _ = run(inp=T + '10 3a7f 1f 1abc 1f 2000 18 0')
check(o == '''s = 2, g = 0, p = 0 -> liniar 0x00403A7F: p1 = 1, p2 = 3, d = 0xA7F
s = 3, g = 1, p = 3 -> liniar 0x08001ABC: p1 = 32, p2 = 1, d = 0xABC
s = 3, g = 1, p = 3 -> trap
s = 3, g = 0, p = 0 -> trap
''', 'exemplu', o)
run(inp='1 0', code=1)
ok('segmentare IA-32')
