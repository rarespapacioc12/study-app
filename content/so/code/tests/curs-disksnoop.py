from harness import *
t = '1946.29186700 R 8 0.27\n1946.33965000 R 8 0.26\n1948.34585000 W 8192 0.96\n1950.43251000 R 4096 0.56\n1951.74121000 R 4096 0.35\n'
out, _ = run(inp=t)
check(out == 'citiri: 4, 8208 octeti\nscrieri: 1, 8192 octeti\nlatenta medie: 0.48 ms, maxima: 0.96 ms\ninterval: 5.45 s\n', 'tabelul din curs', out); ok('tabelul din curs')
run(inp='', code=1); run(inp='1 X 2 3\n', code=1); run(inp='1 R\n', code=1); run(inp='abc', code=1); ok('intrare greșită')
