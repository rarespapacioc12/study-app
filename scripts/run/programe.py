"""Compilează programele C și C++ din /w și rulează testele din /w/tests/<nume>.py, fiecare în folderul lui."""
import glob, os, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

def one(src):
    name, ext = os.path.splitext(os.path.basename(src)); d = f'/tmp/{name}'; os.makedirs(d); test = f'/w/tests/{name}.py'
    cc = ['gcc', '-std=gnu17', '-O1', '-Wall', '-Wextra', '-Werror', '-Wno-unused-parameter', '-pthread'] if ext == '.c' else ['g++', '-std=c++20', '-O2', '-Wall', '-Wno-sign-compare', '-Wno-unused-result']
    r = subprocess.run([*cc, '-o', d + '/prog', src], capture_output=True, text=True)
    if r.returncode: return name, False, r.stderr[:1500]
    if not os.path.exists(test): return name, False, 'FAIL lipsesc testele'
    try: r = subprocess.run([sys.executable, test], cwd=d, capture_output=True, text=True, timeout=60, env={**os.environ, 'PYTHONPATH': '/w/tests:/checks', 'NUME': name})
    except subprocess.TimeoutExpired: return name, False, 'FAIL timp depășit'
    return name, r.returncode == 0 and 'FAIL' not in r.stdout and 'ok ' in r.stdout, r.stdout + r.stderr[-1500:]

files = sorted(glob.glob('/w/*.cpp') + glob.glob('/w/*.c')); files = [f for f in files if len(sys.argv) < 2 or os.path.splitext(os.path.basename(f))[0] in sys.argv[1:]]
with ThreadPoolExecutor(4) as ex:
    for name, ok, out in ex.map(one, files): print(f'== {name} exit={0 if ok else 1}\n{out.strip()}')
