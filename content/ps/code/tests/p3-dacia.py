from harness import *
m = program()
# independent: 1000 de mașini: 700 Tanger (133 defecte), 200 Mioveni (12), 100 Casablanca (19)
ok('Mioveni', m['dupa_defect']['Mioveni'] == F(12, 133 + 12 + 19) == F(3, 41))
ok('total', m['p_defect'] == F(164, 1000) and sum(m['dupa_defect'].values()) == 1)
