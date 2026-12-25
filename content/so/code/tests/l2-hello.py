from harness import *
out, err = run()
check(out == 'Hello, World!\n' and err == '', 'mesajul', out); ok('mesajul')
nm = subprocess.run(['nm', '-u', './prog'], capture_output=True, text=True).stdout
check('write@' in nm and not re.search(r'printf|puts|perror|exit@', nm.replace('_exit@', '')), 'doar apeluri de sistem', nm); ok('fără funcții de bibliotecă')
r = subprocess.run(['./prog'], stdout=open('/dev/full', 'w'), stderr=subprocess.PIPE, text=True)
check(r.returncode == 1 and 'eroare' in r.stderr, 'disc plin', r); ok('eroarea de scriere e semnalată')
open('s.c', 'w').write('#define _GNU_SOURCE\n#include <sys/syscall.h>\n#include <unistd.h>\nssize_t write(int d,const void*b,size_t n){return syscall(SYS_write,d,b,n>3?3:n);}')
subprocess.run(['gcc', '-shared', '-fPIC', '-o', 's.so', 's.c'], check=True)
r = subprocess.run(['./prog'], capture_output=True, text=True, env={'LD_PRELOAD': './s.so'})
check(r.stdout == 'Hello, World!\n', 'scrieri parțiale', r); ok('scrieri parțiale')
