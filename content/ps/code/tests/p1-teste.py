from harness import *
m = program()
ok('intervalul', (min(m['posibile']), max(m['posibile'])) == (F(7, 10), F(8, 10)))
# independent: 10 pacienți egal probabili, toate alegerile a 9, respectiv 8 detectați
v = {len(set(a) & set(b)) for a in combinations(range(10), 9) for b in combinations(range(10), 8)}
ok('extremele se ating', v == {7, 8})
ok('cazul independent', 0.7 <= 0.72 <= 0.8 and F(9, 10) * F(8, 10) in m['posibile'])
