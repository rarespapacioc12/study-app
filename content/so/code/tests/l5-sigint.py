from harness import *
M = 'Am primit SIGINT, dar continui.\n'
for s in (signal.SIGQUIT, signal.SIGTERM, signal.SIGKILL, signal.SIGHUP):
    p = start(); check(p.stdout.readline() == f'pid: {p.pid}\n', 'pid')
    for _ in range(5):
        p.send_signal(signal.SIGINT); check(p.stdout.readline() == M, 'mesajul handler-ului')
    check(p.poll() is None, 'programul rulează după SIGINT')
    p.send_signal(s); check(p.wait(5) == -s, f'{s.name} îl oprește', p.returncode)
ok('SIGINT nu oprește programul; QUIT, TERM, KILL, HUP îl opresc')
