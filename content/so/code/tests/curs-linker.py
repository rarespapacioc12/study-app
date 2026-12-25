from harness import *
check(run()[0] == 'cos(0) = 1.0\n' and run('libm.so.6', 'exp')[0] == 'exp(0) = 1.0\n', 'încărcare'); ok('bibliotecă încărcată la execuție')
check('cannot open shared object' in run('libnuexista.so', code=1)[1], 'lipsă'); check('undefined symbol' in run('libm.so.6', 'nuexista', code=1)[1], 'simbol'); ok('bibliotecă sau simbol lipsă')
open('main.c', 'w').write('#include <math.h>\n#include <stdio.h>\nint main(int argc, char *argv[]) { (void)argv; printf("%.3f\\n", sqrt(argc + 1.0)); return 0; }\n')
sh = lambda c: subprocess.run(c, shell=True, capture_output=True, text=True)
check(sh('gcc -c main.c').returncode == 0 and os.path.exists('main.o'), 'compilare'); nm = sh('nm main.o').stdout
check(re.search(r'^ +U sqrt$', nm, re.M) and re.search(r'^0+ T main$', nm, re.M), 'main.o', nm); ok('main.o: sqrt nedefinit, main la adresa 0')
r = sh('gcc -o main main.o'); check(r.returncode and 'undefined reference to `sqrt' in r.stderr, 'fără -lm', r.stderr); ok('fără -lm: eroare de la linker')
check(sh('gcc -o main main.o -lm').returncode == 0 and sh('./main').stdout == '1.414\n' and 'libm.so.6' in sh('ldd ./main').stdout, 'main'); ok('cu -lm: executabil care cere libm la încărcare')
