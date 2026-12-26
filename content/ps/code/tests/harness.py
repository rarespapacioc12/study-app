"""Ajutor pentru teste: `m = program()` rulează programul (fără ferestre), `m['f']` dă o funcție sau o variabilă a lui, `m['iesire']` textul afișat."""
import contextlib, io, sys
from ps import *

def program(**înlocuiri):
    """înlocuiri: text de schimbat în sursă înainte de rulare, ex. program(**{'N = 1_000_000': 'N = 1000'})."""
    s = open(sys.argv[1], encoding='utf8').read()
    for a, b in înlocuiri.items():
        assert a in s, a
        s = s.replace(a, b)
    out, ns = io.StringIO(), {'__name__': '__main__'}
    with contextlib.redirect_stdout(out): exec(compile(s, sys.argv[1], 'exec'), ns)
    ns['iesire'] = out.getvalue()
    return ns

def ok(nume, conditie):
    print(('ok ' if conditie else 'FAIL ') + nume)

def aproape(nume, a, b, eps=1e-9):
    print(f'ok {nume}' if abs(float(a) - float(b)) <= eps else f'FAIL {nume}: {float(a)} față de {float(b)} (eps {eps})')
