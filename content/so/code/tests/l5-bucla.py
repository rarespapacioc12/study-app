from harness import *
def porneste():
    p = start(); check(p.stdout.readline() == f'pid: {p.pid}\n', 'își afișează pid-ul'); return p
def stare(p): return open(f'/proc/{p.pid}/stat').read().rsplit(')', 1)[1].split()[0]
def asteapta(p, litere):
    for _ in range(2000):
        if stare(p) in litere: return
        time.sleep(.002)
    check(False, f'starea {litere}', stare(p))
for s in 'INT TERM KILL HUP USR1 QUIT SEGV'.split():
    p = porneste(); subprocess.run(['bash', '-c', f'kill -{s} {p.pid}'], check=True)
    check(p.wait(5) == -getattr(signal, 'SIG' + s), f'{s} termină procesul', p.returncode)
ok('INT, TERM, KILL, HUP, USR1, QUIT, SEGV termină procesul')
p = porneste()
p.send_signal(signal.SIGCHLD); p.send_signal(signal.SIGSTOP); asteapta(p, 'T')
p.send_signal(signal.SIGCONT); asteapta(p, 'SR')
p.kill(); p.wait(5); ok('SIGCHLD e ignorat, SIGSTOP oprește, SIGCONT reia')
