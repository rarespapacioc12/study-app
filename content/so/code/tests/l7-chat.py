from harness import *
for i in range(30):
    c = [start('A'), start('B')] if i % 2 else [start('B'), start('A')][::-1]; a, b = c
    def zi(p, s): p.stdin.write(s + '\n'); p.stdin.flush()
    zi(a, 'salut'); check(b.stdout.readline() == 'A: salut\n', 'A->B')
    zi(b, 'buna ziua'); check(a.stdout.readline() == 'B: buna ziua\n', 'B->A')
    zi(a, 'unu'); zi(b, 'doi'); zi(a, 'trei')     # simultan
    check([b.stdout.readline(), b.stdout.readline()] == ['A: unu\n', 'A: trei\n'] and a.stdout.readline() == 'B: doi\n', 'simultan')
    a.stdin.close(); check(b.stdout.readline() == 'A a iesit\n', 'ieșire')
    zi(b, 'pa'); check(a.stdout.readline() == 'B: pa\n', 'după ieșirea lui A'); b.stdin.close()
    check(a.stdout.readline() == 'B a iesit\n' and a.wait(5) == 0 and b.wait(5) == 0, 'terminare')
ok('30 de conversații, pornite în ambele ordini'); run(code=1); run('C', code=1); ok('argumente greșite')
