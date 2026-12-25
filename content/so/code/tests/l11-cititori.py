from harness import *
def verifica(out, m, k):
    L = out.splitlines(); a, cit, scr = 0, [], []
    for l in L[:-1]:
        x = re.fullmatch(r'(Cititorul|Scriitorul) (\d+): a = (\d+)', l); check(x, 'formatul', l); i, v = int(x[2]), int(x[3])
        if x[1] == 'Scriitorul': a = i; scr.append(i)
        else: cit.append(i)
        check(v == a, 'valoarea citită este ultima scrisă', out)
    check(sorted(cit) == list(range(1, m + 1)) and sorted(scr) == list(range(1, k + 1)) and L[-1] == f'final: a = {a}', 'toate firele', out)
for m, k in [(5, 3), (1, 1), (10, 10), (30, 5)] * 8: verifica(run(m, k)[0], m, k)
ok('fiecare cititor vede ultima valoare scrisă')
check(run(code=1)[1] and run(0, 3, code=1)[1], 'argumente'); ok('argumente invalide')
