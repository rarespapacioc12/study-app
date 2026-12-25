from harness import *
open('foo', 'w').write('x' * 5000); os.chmod('foo', 0o640)
def cere(f):
    o = run(f)[0]; return [int(x) for x in re.findall(r': (\d+)', o)], o
(d, b, m), o = cere('foo'); s = os.stat('foo')
check(d == 5000 and b == s.st_blocks * 512 and '640' in o, 'fișier obișnuit', o); ok('5000 de octeți')
with open('gol', 'wb') as f: f.truncate(10 ** 7)
(d, b, m), o = cere('gol')
check(d == 10 ** 7 and b < d, 'fișier cu goluri', o); ok('st_size nu este spațiul ocupat pe disc')
check('No such file' in run('nimic', code=2)[1], 'lipsă'); ok('fișier inexistent: codul 2 = ENOENT')
run(code=1); ok('fără argumente')
