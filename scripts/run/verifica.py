"""Rulează verificările Python, C și C++ din /in/checks.json; scrie rezultatele ca JSON."""
import contextlib, glob, io, json, multiprocessing as mp, os, subprocess, sys, tempfile
sys.path.insert(0, '/w')

def python(c, q):
    out, ns = io.StringIO(), {}
    try:
        with contextlib.redirect_stdout(out):
            for f in glob.glob('/w/*.py'): exec(f'from {os.path.basename(f)[:-3]} import *', ns)
            exec(c.get('decl', ''), ns)
            try: code = compile(c['expr'], 'expr', 'eval')
            except SyntaxError: exec(c['expr'], ns)
            else:
                v = eval(code, ns)
                if v is not None: print(v)
        q.put(out.getvalue())
    except BaseException as e: q.put(f'{out.getvalue()}\nerror {type(e).__name__}: {e}')

def cpp(c):
    with tempfile.TemporaryDirectory() as d:
        open(d + '/a.cpp', 'w').write('#include "/tmp/pch/std.h"\nusing namespace std;\n' + c.get('decl', '') + '\nint main() {\n' + c['expr'] + '\n}\n')
        r = subprocess.run(['g++', '-std=c++20', '-O1', '-w', '-o', d + '/a', d + '/a.cpp'], capture_output=True, text=True)
        if r.returncode: return 'error ' + r.stderr
        r = subprocess.run([d + '/a'], capture_output=True, text=True, timeout=10)
        return r.stdout + (f'\nerror cod {r.returncode}' if r.returncode else '')

C_HEAD = '#define _GNU_SOURCE\n' + ''.join(f'#include <{h}>\n' for h in 'stdio.h stdlib.h string.h errno.h unistd.h fcntl.h signal.h pthread.h semaphore.h limits.h time.h stdatomic.h stdbool.h stdint.h sys/types.h sys/stat.h sys/wait.h sys/mman.h sys/time.h sys/socket.h sys/un.h netinet/in.h arpa/inet.h'.split())
def c17(c):
    with tempfile.TemporaryDirectory() as d:
        open(d + '/a.c', 'w').write(C_HEAD + c.get('decl', '') + ('' if 'int main' in c.get('decl', '') else '\nint main(void) {\n' + c['expr'] + '\nreturn 0;\n}\n'))
        r = subprocess.run(['gcc', '-std=gnu17', '-O0', '-w', '-pthread', '-o', d + '/a', d + '/a.c'], capture_output=True, text=True)
        if r.returncode: return 'error ' + r.stderr
        r = subprocess.run([d + '/a'], cwd=d, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=10)
        return r.stdout + (f'\nerror cod {r.returncode}' if r.returncode else '')

def one(c):
    if c.get('lang') == 'c':
        try: return c17(c)
        except subprocess.TimeoutExpired: return 'error timp depășit'
    if c.get('lang') == 'cpp':
        try: return cpp(c)
        except subprocess.TimeoutExpired: return 'error timp depășit'
    q = mp.Queue(); p = mp.Process(target=python, args=(c, q)); p.start()
    try: return q.get(timeout=8)
    except Exception: return 'error timp depășit'
    finally: p.kill()

if __name__ == '__main__':
    from concurrent.futures import ThreadPoolExecutor
    cs = json.load(open('/in/checks.json'))
    if any(c.get('lang') == 'cpp' for c in cs):
        os.makedirs('/tmp/pch'); open('/tmp/pch/std.h', 'w').write('#include <bits/stdc++.h>\n')
        subprocess.run(['g++', '-std=c++20', '-O1', '-w', '-x', 'c++-header', '/tmp/pch/std.h'], check=True)
    with ThreadPoolExecutor(4) as ex: json.dump(list(ex.map(one, cs)), sys.stdout)
