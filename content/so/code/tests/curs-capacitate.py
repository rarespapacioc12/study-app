from harness import *
o = run()[0]; check(o == 'receive neblocant pe link gol: niciun mesaj\nsend neblocant: link plin dupa 65536 octeti\n', 'capacitate', o); ok('65536 de octeți pe Linux')
