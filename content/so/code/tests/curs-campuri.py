from harness import *
from so import *
check(run('00C0A123', 10, 10, 12)[0] == 'p1 = 3, p2 = 10, d = 0x123 = 291\n', 'IA-32, 4 KB')
check(run('00C0A123', 10, 22)[0] == 'p1 = 3, d = 0xA123 = 41251\n', 'IA-32, 4 MB')
check(run('C0605ABC', 2, 9, 9, 12)[0] == 'p1 = 3, p2 = 3, p3 = 5, d = 0xABC = 2748\n', 'PAE')
A = '8080604567'
check(run(A, 9, 9, 9, 9, 12)[0] == 'p1 = 1, p2 = 2, p3 = 3, p4 = 4, d = 0x567 = 1383\n', 'x86-64, 4 KB')
check(run(A, 9, 9, 9, 21)[0] == 'p1 = 1, p2 = 2, p3 = 3, d = 0x4567 = 17767\n', '2 MB')
check(run(A, 9, 9, 30)[0] == 'p1 = 1, p2 = 2, d = 0x604567 = 6309223\n', '1 GB')
for _ in range(40):
    a = random.randrange(1 << 48); f = list(map(int, re.findall(r'= (\d+)(?=,|\n)', run(f'{a:x}', 9, 9, 9, 9, 12)[0])))
    check((((f[0] << 9 | f[1]) << 9 | f[2]) << 9 | f[3]) << 12 | f[4] == a, a, f)
run(code=1); run('1FFFFFFFF', 10, 10, 12, code=1)
ok('câmpurile adresei')
