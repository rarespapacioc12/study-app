"""Rulează verificările Python primite ca JSON la intrare; argv[1] = folderul cu ps.py. Scrie rezultatele ca JSON."""
import contextlib, io, json, sys, threading, _thread
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, sys.argv[1])

def one(c):
    out, ns = io.StringIO(), {}
    t = threading.Timer(20, _thread.interrupt_main); t.start()
    try:
        with contextlib.redirect_stdout(out):
            exec('from ps import *', ns)
            ns['np'].random.seed(1)
            exec(c.get('decl', ''), ns)
            try: code = compile(c['expr'], 'expr', 'eval')
            except SyntaxError: exec(c['expr'], ns)
            else:
                v = eval(code, ns)
                if v is not None: print(v)
        return out.getvalue()
    except KeyboardInterrupt: return 'error timp depășit'
    except Exception as e: return f'{out.getvalue()}\nerror {type(e).__name__}: {e}'
    finally: t.cancel()

if __name__ == '__main__':
    cs = json.load(sys.stdin)
    with ProcessPoolExecutor(min(3, 1 + len(cs) // 40)) as ex: json.dump(list(ex.map(one, cs, chunksize=8)), sys.stdout)
