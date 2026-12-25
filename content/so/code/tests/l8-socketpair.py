from harness import *
def joc(c, p):
    open('mesaj_copil.txt', 'w').write(c); open('mesaj_parinte.txt', 'w').write(p)
    l = run()[0].splitlines(); a = [x[20:] for x in l if x.startswith('Parintele a primit: ')]; b = [x[18:] for x in l if x.startswith('Copilul a primit: ')]
    check(a == c.splitlines() and b == p.splitlines() and len(a) + len(b) == len(l), 'mesaje', l); return l
for _ in range(50): check(joc('Salut, parinte!\n', 'Salut, copile!\n') == ['Parintele a primit: Salut, parinte!', 'Copilul a primit: Salut, copile!'], 'un schimb')
ok('un schimb, copilul începe')
joc('1\n2\n3\n', 'a\nb\nc\n'); joc('1\n2\n3', 'a'); joc('1\n', 'a\nb\nc\nd\n'); joc('', 'a\nb\n'); joc('', ''); ok('mai multe linii, lungimi diferite, fișier gol')
os.remove('mesaj_parinte.txt'); _, e = run(code=1); check('mesaj_parinte.txt' in e, 'fișier lipsă', e); ok('fișier lipsă')
