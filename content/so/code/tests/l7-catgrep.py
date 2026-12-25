from harness import *
open('f.txt', 'w').write(''.join(f'linia {i}\n' for i in range(50000)))
for s in ('linia 49', '7$', 'linia'):
    want = subprocess.run(f"cat f.txt | grep '{s}'", shell=True, capture_output=True, text=True).stdout
    check(run('f.txt', s)[0] == want and want, s)
ok('aceeași ieșire ca în shell, și peste capacitatea pipe-ului')
check(run('f.txt', 'zzz', code=1)[0] == '', 'nimic găsit'); _, e = run('lipsa', 'x', code=1); check('lipsa' in e, 'fișier lipsă', e); run(code=1); ok('erori')
