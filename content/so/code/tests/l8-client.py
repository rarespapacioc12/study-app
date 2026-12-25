from harness import *
import fcntl, socket, threading
lock = open('/tmp/port5000', 'w'); fcntl.flock(lock, fcntl.LOCK_EX)     # serverul dat ascultă mereu pe 5000
_, e = run(inp='x\n', code=1); check('connect: Connection refused' in e, 'fără server', e); ok('fără server: connect raportează eroarea')
subprocess.run(['gcc', '-o', 'server', '/w/l8-server.c'], check=True); srv = subprocess.Popen(['./server'], stdout=subprocess.DEVNULL)
try:
    for _ in range(200):
        try: socket.create_connection(('127.0.0.1', 5000)).close(); break
        except OSError: time.sleep(0.02)
    check(run(inp='unu\ndoi\n\ntrei')[0] == 'unu\ndoi\n\ntrei', 'ecou'); check(run(inp='')[0] == '', 'fără linii')
    big = ''.join('x' * k + '\n' for k in (1022, 1023, 1024, 3000, 4095, 9000)); check(run(inp=big)[0] == big, 'linii lungi')
    ok('ecou cu serverul din anexă, și linii mai lungi decât bufferul lui')
finally: srv.kill(); srv.wait()
# server care răspunde pe bucăți, apoi închide
s = socket.socket(); s.bind(('127.0.0.1', 0)); s.listen()
def bucati():
    c = s.accept()[0]; d = c.recv(100)
    for x in d: c.sendall(bytes([x])); time.sleep(0.002)
    c.recv(100); c.close()
threading.Thread(target=bucati, daemon=True).start()
o, e = run('127.0.0.1', s.getsockname()[1], inp='bucati\ndoi\n', code=1); check(o == 'bucati\n' and 'serverul a inchis' in e, 'bucăți', (o, e)); ok('ecou pe bucăți, server care închide')
run('nu.e.ip', code=1); ok('adresă greșită')
