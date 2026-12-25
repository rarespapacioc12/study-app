DEFINE p_job = 'SA_REP'
DEFINE p_dep = ''
DEFINE p_sal = 9000
PROMPT job SA_REP, salariu 9000
@/w/code/l6-cautare.sql
DEFINE p_job = ''
DEFINE p_dep = 80
PROMPT departament 80, salariu 9000
@/w/code/l6-cautare.sql
DEFINE p_job = 'SA_REP'
PROMPT toate trei
@/w/code/l6-cautare.sql
DEFINE p_job = ''
DEFINE p_dep = ''
DEFINE p_sal = ''
PROMPT fara filtre
@/w/code/l6-cautare.sql
DEFINE p_job = 'NIMIC'
PROMPT job inexistent
@/w/code/l6-cautare.sql
