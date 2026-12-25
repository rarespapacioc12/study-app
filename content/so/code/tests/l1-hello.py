from harness import *
out, err = run()
check(out == 'Hello, World!\n' and len(out) == 14 and err == '', 'mesajul are 14 octeți', out); ok('afișează mesajul, 14 octeți')
ldd = subprocess.run(['ldd', './prog'], capture_output=True, text=True).stdout
check('libc.so.6' in ldd and 'ld-linux' in ldd, 'bibliotecile', ldd); ok('ldd arată libc și încărcătorul dinamic')
nm = subprocess.run(['nm', './prog'], capture_output=True, text=True).stdout
check(re.search(r'^ +U puts@', nm, re.M) and re.search(r'^[0-9a-f]+ T main$', nm, re.M), 'simbolurile', nm); ok('nm: main în text, puts nedefinit')
check('printf' not in nm, 'printf a fost înlocuit', nm); ok('printf nu mai apare')
b = open('./prog', 'rb').read(18)
check(b[:4] == b'\x7fELF' and b[16] in (2, 3), 'executabil ELF', b); ok('format ELF')
