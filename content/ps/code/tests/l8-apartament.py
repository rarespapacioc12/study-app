from harness import *
m = program()
cs, opt = m['castig'], m['optim']
# independent: toate ordinile, pentru n mic
def exh(n, k):
    bune = 0
    for s in permutations(range(n)):
        a = next((x for x in s[k:] if k == 0 or x < min(s[:k])), None)
        bune += a == 0
    return bune / factorial(n)
ok('formula, exhaustiv', all(abs(exh(n, k) - cs(n, k)) < 1e-12 for n in range(1, 8) for k in range(n)))
ok('pragul este optim între toate strategiile', all(abs(opt([0] * n + [1])[0] - cs(n, m['prag_optim'](n))) < 1e-12 for n in range(1, 60)))
# toate strategiile posibile pentru n = 4: orice mulțime de poziții la care acceptăm
def strat(n, poz):
    b = 0
    for s in permutations(range(n)):
        a = next((s[i] for i in range(n) if s[i] == min(s[:i + 1]) and i + 1 in poz), None)
        b += a == 0
    return b / factorial(n)
ok('toate submulțimile de poziții', all(abs(max(strat(n, c) for r_ in range(n + 1) for c in combinations(range(1, n + 1), r_)) - opt([0] * n + [1])[0]) < 1e-12 for n in range(1, 7)))
ok('n = 30', m['k_opt'] == 11)
aproape('n = 30', m['sim_a'], cs(30, 11), 0.0097)
aproape('limita', cs(1000, m['prag_optim'](1000)), exp(-1), 1e-3)
# uniform: probabilitate totală peste N
u = lambda M, k: sum(cs(n, k) for n in range(k + 1, M + 1)) / M
ok('N uniform', abs(u(100, m['k_c']) - m['p_c']) < 1e-12 and max(range(100), key=lambda k: u(100, k)) == m['k_c'])
aproape('N uniform, simulat', m['sim_c'], m['p_c'], 0.009)
aproape('2/e²', opt([0] + [1 / 1500] * 1500)[0], 2 * exp(-2), 1e-3)
# insule: mai bine decât orice prag simplu
pr = max((cs(3, k) if k < 3 else 0) / 2 + cs(100, k) / 2 for k in range(100))
ok('fără prag unic', m['p_insule'] > pr + 0.01 and len(m['sarite']) > 0)
print(m['iesire'])
