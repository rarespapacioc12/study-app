from harness import *
from so import *
check(run(inp='4 3 4 6 1\n4 3 4 6 1\n4 3 4 6 1\n')[0] == 'pagini: 12, cadre: 4, economie: 8\n', 'C9:38')
check(run(inp='5 3 4 6 1 0\n6 3 4 6 1 2 5\n5 3 4 6 1 7\n')[0] == 'pagini: 16, cadre: 8, economie: 8\n', 'cu pagini private')
run(inp='2 1', code=1)
ok('cadre distincte')
