from harness import *
from so import *
o, _ = run(inp='10 5\n3 11 13 7 27 2 23 40 8 5\n23 3 13 27 33 4')
check(o == 'pagina 23: lista 3, 3 comparări -> cadrul 40\npagina 3: lista 3, 1 comparări -> cadrul 11\npagina 13: lista 3, 2 comparări -> cadrul 7\npagina 27: lista 7, 1 comparări -> cadrul 2\npagina 33: lista 3, 3 comparări -> trap\npagina 4: lista 4, 0 comparări -> trap\n', 'exemplu', o)
for _ in range(40):
    m = {random.randrange(500): random.randrange(99) for _ in range(20)}; q = [random.randrange(500) for _ in range(9)] + list(m)[:9]
    o, _ = run(inp=f"7 {len(m)}\n{' '.join(f'{p} {f}' for p, f in m.items())}\n{' '.join(map(str, q))}")
    check(re.findall(r'-> (.*)', o) == [f'cadrul {m[p]}' if p in m else 'trap' for p in q], 'căutare', o)
run(inp='0 0', code=1); run(inp='5 2 1 1', code=1)
ok('tabelă hash')
