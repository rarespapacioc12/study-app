from harness import *
want = f"""khello: foo
khello foo: 0
khello: {'a' * 99}
khello 99: 0
khello 100: -1 ENAMETOOLONG
khello NULL: -1 EFAULT
khello neterminat: -1 EFAULT
kcp 10: 10
copiat bine: 1, restul neatins: 1
kcp 0: 0
kcp 200000: 65536
copiat bine: 1, restul neatins: 1
kcp -1: 65536
kcp sursa NULL: -1 EFAULT
kcp destinatie NULL: -1 EFAULT
kcp peste capat: -1 EFAULT
kcp suprapus: 6
ababcdef
kconcat 20: 6
foobar, restul neatins: 1
kconcat 7: 6
kconcat mic: -1 ENAMETOOLONG
kconcat mic: -1 ENAMETOOLONG
kconcat mic: -1 ENAMETOOLONG
kconcat mic: -1 EINVAL
destinatie neatinsa: 1
kconcat s1 gol: 3
bar
kconcat goale: 0
gol: 1
kconcat s2 NULL: -1 EFAULT
kconcat dst NULL: -1 EFAULT
kconcat len urias: 6
kconcat peste limita: -1 ENAMETOOLONG
"""
out, _ = run()
check(out == want, 'macheta', out); ok('khello, kcp și kconcat pe machetă: rezultate, limite, erori, memorie eliberată')
