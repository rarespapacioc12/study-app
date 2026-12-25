"""Ajutor pentru teste: rulează ./prog, compilat din <nume>.c, în folderul temporar curent."""
import os, random, re, signal, subprocess, time

def run(*args, inp='', timeout=10, code=0):
    """Rulează programul; întoarce (stdout, stderr). `code` = codul de ieșire așteptat; None = oricare, negativ = semnal."""
    r = subprocess.run(['./prog', *map(str, args)], input=inp, capture_output=True, text=True, timeout=timeout)
    if code is not None and r.returncode != code: raise SystemExit(f'FAIL cod {r.returncode}, așteptat {code}, pentru {args}\n{r.stdout}\n{r.stderr}')
    return r.stdout, r.stderr

def start(*args, **kw):
    """Pornește programul fără să îl aștepte (semnale, FIFO, socket-uri)."""
    return subprocess.Popen(['./prog', *map(str, args)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, **kw)

def check(cond, what, info=''):
    if not cond: raise SystemExit(f'FAIL {what}\n{info}')

def ok(what): print('ok', what)
