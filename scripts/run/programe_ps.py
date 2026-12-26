"""Rulează programele din <materie>/code, fiecare cu testul lui din code/tests (fișierul test importă programul)."""
import glob, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
root, only = sys.argv[1], sys.argv[2:]

def one(src):
    name = os.path.splitext(os.path.basename(src))[0]; test = f'{root}/code/tests/{name}.py'
    if not os.path.exists(test): return name, False, 'FAIL lipsesc testele'
    env = {**os.environ, 'PYTHONPATH': os.pathsep.join([f'{root}/checks', f'{root}/code/tests'])}
    try: r = subprocess.run([sys.executable, '-X', 'utf8', '-B', test, src], capture_output=True, encoding='utf8', timeout=90, env=env)
    except subprocess.TimeoutExpired: return name, False, 'FAIL timp depășit'
    return name, r.returncode == 0 and 'FAIL' not in r.stdout and 'ok ' in r.stdout, r.stdout + (r.stderr[-1500:] if r.returncode else '')

files = [f for f in sorted(glob.glob(f'{root}/code/*.py')) if not only or os.path.splitext(os.path.basename(f))[0] in only]
with ThreadPoolExecutor(3) as ex:
    for name, ok, out in ex.map(one, files): print(f'== {name} exit={0 if ok else 1}\n{out.strip()}')
