from harness import *
o, _e = run()
check(o.splitlines() == ['signal ... wait: A este înăuntru, B trece, C trece', 'wait ... wait: la al doilea wait, A se blochează', 'fără signal: A a ieșit, B se blochează', 'fără wait: A este înăuntru, B trece'], 'ieșirea', o)
ok('cele patru folosiri greșite')
