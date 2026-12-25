from harness import *
os.mkdir('acasa'); d = os.path.realpath('acasa')
out, _ = run('acasa')
want = f"""$ pwd
{d}
$ touch foo
$ ls
foo
$ cp foo bar
$ ls
bar foo
$ mv bar baz
$ ls
baz foo
$ rm baz
$ ls
foo
$ mkdir test
$ cd test/
$ pwd
{d}/test
$ cd ..
$ rmdir test
$ echo hello
hello
$ echo hello > hello.txt
$ cat hello.txt
hello
"""
check([l.rstrip() for l in out.splitlines()] == want.splitlines(), 'sesiunea din laborator', out); ok('sesiunea din laborator')
sh = subprocess.run(['sh', '-c', 'mkdir b && cd b && touch foo && ls && cp foo bar && ls && mv bar baz && ls && rm baz && ls && mkdir test && rmdir test && echo hello > hello.txt && cat hello.txt'], capture_output=True, text=True)
check(sh.returncode == 0 and sh.stdout.split() == 'foo bar foo baz foo foo hello'.split(), 'aceeași sesiune în shell', sh.stdout); ok('comenzile reale dau același rezultat')
check(sorted(os.listdir('acasa')) == ['foo', 'hello.txt'], 'ce rămâne'); ok('rămân foo și hello.txt')
check('No such file' in run('nimic', code=1)[1], 'folder lipsă'); run(code=1); ok('erori')
