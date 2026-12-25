from harness import *
N0 = 400000; ciur = bytearray([1]) * (N0 + 1); ciur[0:2] = b'\0\0'
for i in range(2, 700):
    if ciur[i]: ciur[i * i::i] = bytes(len(range(i * i, N0 + 1, i)))
def prim(x): return x > 1 and all(x % d for d in range(2, int(x**0.5) + 1))
def citeste(o, k):
    c = re.findall(r'^COPIL: (\d+), PARINTE: (\d+)$', o, re.M); check(len(c) == k and len({x[0] for x in c}) == k and len({x[1] for x in c}) == 1, 'pid-uri', o)
    r = [(int(a), int(b), int(p), int(s) if s else None) for a, b, p, s in re.findall(r'^copil \d+: \[(\d+), (\d+)\] a gasit (\d+) numere prime(?:\nsi a fost oprit la (\d+))?$', o, re.M)]
    check(len(r) == k and int(re.search(r'in total (\d+) de', o)[1]) == sum(x[2] for x in r), 'total', o); return r
for n, k in [(100, 10), (100, 7), (10, 3), (1, 1), (5, 5), (N0, 8), (2, 1)]:
    r = citeste(run(n, k)[0], k); check(r[0][0] == 1 and r[-1][1] == n and all(r[i][1] + 1 == r[i + 1][0] for i in range(k - 1)), 'intervale', r)
    l = [b - a + 1 for a, b, _, _ in r]; check(max(l) - min(l) <= 1 and all(p == sum(ciur[a:b + 1]) and s is None for a, b, p, s in r), 'prime', r)
ok('intervale și numere prime, și când K nu împarte N')
for _ in range(5):                                  # un singur copil întrerupt
    n = 6000000; p = start(n, 3); l = [p.stdout.readline() for _ in range(3)]
    os.kill(int(l[1].split()[1][:-1]), signal.SIGINT); o = ''.join(l) + p.stdout.read(); r = citeste(o, 3)
    check(p.wait(5) == 0 and sum(x[3] is not None for x in r) == 1, 'un întrerupt', o)
    a, b, c, s = next(x for x in r if x[3]); check(a <= s <= b and (s - a > 100000 or c == sum(map(prim, range(a, s)))), 'număr parțial', (a, b, c, s))
ok('SIGINT la un copil: numărul la care a rămas')
for _ in range(20):                                 # Ctrl-C: tot grupul
    p = start(2000000000, 4, start_new_session=True); l = p.stdout.readline(); os.killpg(p.pid, signal.SIGINT); o = l + p.stdout.read()
    r = citeste(o, 4); check(p.wait(5) == 0 and all(s and a <= s <= b for a, b, _, s in r), 'Ctrl-C', o)
ok('SIGINT la tot grupul: părintele afișează rezultatele')
for bad in [(), (10,), (0, 1), (10, 0), (3, 4)]: run(*bad, code=1)
ok('argumente greșite')
