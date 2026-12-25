from harness import *
for _ in range(10): check(run()[0] == 'a = 2000000\n', 'exact două milioane')
ok('cu mutex rezultatul este mereu 2000000')
