from harness import *
m = program()
ok('prime: niciuna', all(m['gasite'][n] == [] for n in (2, 3, 5, 7)))
ok('compuse: există', len(m['gasite'][4]) > 0 and len(m['gasite'][6]) > 0)
# independent: după mărimi, pentru numere prime mai mari
def exista(n): return any(a * b % n == 0 and max(0, a + b - n) <= a * b // n <= min(a, b) for a in range(1, n) for b in range(1, n))
ok('11, 13, 97', not any(exista(q) for q in (11, 13, 97)) and exista(9))
nr6 = sum(comb(6, a) * comb(a, a * b // 6) * comb(6 - a, b - a * b // 6) for a in range(1, 6) for b in range(1, 6) if a * b % 6 == 0)
ok('numărul pentru 6', len(m['gasite'][6]) == nr6)
