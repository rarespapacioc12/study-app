from harness import *
run('consumator', code=1); run('producator'); check(os.path.exists('/dev/shm/OS'), 'obiectul rămâne'); ok('obiectul supraviețuiește producătorului')
check(run('consumator')[0] == 'HelloWorld!\n', 'mesaj'); check(not os.path.exists('/dev/shm/OS'), 'șters'); run(code=1); ok('HelloWorld!')
