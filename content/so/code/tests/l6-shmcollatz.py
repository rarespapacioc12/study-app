from harness import *
def seq(n):
    r = [n]
    while n != 1: n = n // 2 if n % 2 == 0 else 3 * n + 1; r.append(n)
    return r
def verifica(nums):
    l = run(*nums)[0].splitlines(); p = l[0].split()[-1]; k = len(nums)
    check(l[0].startswith('Starting parent ') and len(l) == 2 * k + 2, 'linii', l)
    check(all(re.fullmatch(rf'Done Parent {p} Me \d+', x) for x in l[1:k + 1]), 'întâi copiii', l)
    check(l[k + 1:-1] == [f'{n}: ' + ' '.join(map(str, seq(n))) + '.' for n in nums], 'șirurile în ordinea argumentelor', l)
    check(re.fullmatch(rf'Done Parent \d+ Me {p}', l[-1]), 'părintele', l)
    check(not [f for f in os.listdir('/dev/shm') if f.startswith('collatz_')], 'obiect rămas')
for _ in range(20): verifica([9, 16, 25, 36])
ok('exemplul, de 20 de ori, fără obiecte rămase')
verifica([1]); verifica([837799, 27]); verifica(list(range(1, 40))); ok('cazuri limită, zone de mai multe pagini')
run(code=1); run(0, code=1); run(5, 'x', code=1); _, e = run(18446744073709551615, code=1); check('nu incape' in e, 'depășire', e)
check(not [f for f in os.listdir('/dev/shm') if f.startswith('collatz_')], 'obiect rămas'); ok('erori')
