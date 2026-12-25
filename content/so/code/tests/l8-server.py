from harness import *
import fcntl, socket
lock = open('/tmp/port5000', 'w'); fcntl.flock(lock, fcntl.LOCK_EX)
p = start()
def con():
    for _ in range(200):
        try: return socket.create_connection(('127.0.0.1', 5000), timeout=5)
        except OSError: time.sleep(0.02)
    check(False, 'nu ascultă')
try:
    a = con(); a.sendall(b'salut\n'); check(a.recv(100) == b'salut\n', 'ecou'); ok('ecou')
    b = con(); b.sendall(b'eu\n'); b.settimeout(0.3)
    try: b.recv(100); check(False, 'al doilea client servit prea devreme')
    except TimeoutError: ok('al doilea client se conectează, dar așteaptă')
    a.sendall(b'inca\n'); check(a.recv(100) == b'inca\n', 'primul'); a.close(); b.settimeout(5); check(b.recv(100) == b'eu\n', 'al doilea'); b.close(); ok('servit după plecarea primului')
    _, e = run(code=1); check('bind: Address already in use' in e, 'port ocupat', e); ok('port ocupat')
finally: p.kill(); p.wait()
