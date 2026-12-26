from harness import *
m = program()
ok('atomii', sorted(map(sorted, m['atomi'])) == [[1], [2], [3], [4, 5, 6]])
g = sigma(range(1, 7), {1, 2}, {2, 3})   # închidere repetată la complement și reuniune
ok('aceeași σ-algebră', g == {frozenset(x) for x in m['sigma_ab']})
ok('16 elemente', len(g) == 16 == len(m['sigma_ab']))
