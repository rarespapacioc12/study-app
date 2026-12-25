from harness import *
open('fisier_a.txt', 'w').close(); open('b.c', 'w').close()
o, e = run()
m = re.search(r'^My PID=(\d+), Child PID=(\d+)$', o, re.M); check(m and m[1] != m[2], 'pid-uri', o)
check(o.endswith(f'Child {m[2]} finished\n'), 'mesaj final', o)
rest = [x for x in o.splitlines() if not x.startswith(('My PID', 'Child '))]
check(rest == sorted(os.listdir('.')), 'lista de fișiere', o)
ok('lista directorului curent, pid-uri, așteptare')
