from harness import *
for _ in range(30):
    o, _ = run(); check(o == 'curatare: worker amanat\nPTHREAD_CANCELED\npartea protejata s-a terminat\ncuratare: worker protejat\nPTHREAD_CANCELED\n', 'ordinea', o)
ok('anulare amânată, stare dezactivată și cleanup handler')
