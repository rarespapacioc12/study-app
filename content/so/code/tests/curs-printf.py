from harness import *
out, err = run()
check(out == 'BAC\n' and 'intors 1 si 2' in err, 'ordinea', out + err); ok('B iese înaintea lui A')
r = subprocess.run(['./prog'], stdout=open('/dev/full', 'w'), stderr=subprocess.PIPE, text=True); check(r.returncode == 1, 'disc plin', r); ok('eroarea lui write')
import pty
m, s = pty.openpty(); p = subprocess.run(['./prog'], stdout=s, stderr=subprocess.PIPE); os.close(s)
check(os.read(m, 100).replace(b'\r', b'') == b'BAC\n', 'terminal'); ok('și pe terminal: A nu se termină cu linie nouă')
