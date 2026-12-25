from harness import *
from so import *
check(run(inp='14000 1000\n346')[0] == '346 -> 14346\n', 'C9:13')
check(run(inp='74000 500\n14')[0] == '14 -> 74014\n', 'C9:7')
check(run(inp='52000 500\n14')[0] == '14 -> 52014\n', 'după mutare')
check(run(inp='6500 2300\n0 1200 2299 2300 4000')[0] == '0 -> 6500\n1200 -> 7700\n2299 -> 8799\n2300 -> trap\n4000 -> trap\n', 'margini')
run(inp='abc', code=1)
ok('relocare cu limită')
