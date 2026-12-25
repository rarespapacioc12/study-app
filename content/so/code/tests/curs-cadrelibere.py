from harness import *
from so import *
check(run(inp='5 14 13 18 20 15\n4')[0] == 'pagina 0 -> cadrul 14\npagina 1 -> cadrul 13\npagina 2 -> cadrul 18\npagina 3 -> cadrul 20\nlibere: 15\n', 'C9:29')
check(run(inp='2 7 9\n3')[0] == 'nu încape: 3 pagini, 2 cadre libere\n', 'prea mare')
run(inp='3 1 2', code=1)
ok('lista cadrelor libere')
