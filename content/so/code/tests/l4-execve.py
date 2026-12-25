from harness import *
import shutil
check(run('/bin/pwd')[0].strip() == os.getcwd(), 'pwd'); ok('calea absolută')
_, e = run('pwd', code=127); check('No such file' in e, 'fără PATH', e); ok('„pwd” nu este căutat în PATH')
shutil.copy('/bin/pwd', 'altpwd')
for c in ['./altpwd', 'altpwd']: check(run(c)[0].strip() == os.getcwd(), 'cale relativă')
ok('calea relativă la directorul curent merge')
open('text', 'w').write('x'); _, e = run('./text', code=127); check('Permission denied' in e, 'neexecutabil', e); run(code=1); ok('erori')
