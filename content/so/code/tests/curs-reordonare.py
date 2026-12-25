from harness import *
o, _ = run(); a, b = o.split('turn, apoi flag: ')
check(re.fullmatch(r'flag, apoi turn: excluziune mutuala in toate cele \d+ stari\n', a), 'ordinea corectă', o)
check(b.startswith('AMBELE') and b.count('\n') == 8, 'contraexemplu cu 7 pași', o)
flag, turn, sc = [False] * 2, 0, set()                      # refacem contraexemplul
for l in b.splitlines()[1:]:
    p, x = l.strip().split(': '); i = int(p[1])
    if x.startswith('turn='): turn = int(x[5:])
    elif x.endswith('=true'): flag[i] = True
    elif x.startswith('flag'): v = x.endswith('true'); check(v == flag[1 - i], 'citire flag', l); sc |= set() if v else {i}
    else: check(int(x[-1]) == turn, 'citire turn', l); sc |= {i} if turn == i else set()
check(sc == {0, 1}, 'ambele în secțiunea critică', o)
ok('contraexemplul este valid')
