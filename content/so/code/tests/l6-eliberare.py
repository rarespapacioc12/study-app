from harness import *
o = run()[0]; check(o == 'dupa shm_unlink, numele: No such file or directory\nprin mapare: scris de copil\neliberat\n', 'mesaje', o)
check(not [f for f in os.listdir('/dev/shm') if f.startswith('eliberare_')], 'obiect rămas'); ok('numele dispare, maparea rămâne')
