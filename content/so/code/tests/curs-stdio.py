from harness import *
import pty
o = run()[0]; check(o == 'Salut\nAB\nSalut\nAB\n', 'pipe', o); ok('în fișier sau pipe: Salut de două ori')
for _ in range(20):
    m, s = pty.openpty(); r = subprocess.run(['./prog'], stdout=s); os.close(s); o = b''
    try:
        while x := os.read(m, 1000): o += x
    except OSError: pass
    os.close(m); check(o == b'Salut\r\nAB\r\nAB\r\n', 'terminal', o)
ok('în terminal: Salut o dată')
