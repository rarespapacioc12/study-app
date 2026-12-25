-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
COLUMN rezultate FORMAT A50
DEFINE p_locatie = 1800
@/w/code/l8-locatie.sql
DEFINE p_locatie = 1700
@/w/code/l8-locatie.sql
DEFINE p_locatie = 9999
@/w/code/l8-locatie.sql
SELECT rezultate FROM mesaje_pnu;
ROLLBACK;
PROMPT abc fara apostrofuri: blocul nu se compileaza
DEFINE p_locatie = abc
@/w/code/l8-locatie.sql
SELECT COUNT(*) AS mesaje FROM mesaje_pnu;
PROMPT 'abc' cu apostrofuri: eroare la executie, prinsa de OTHERS
DEFINE p_locatie = "'abc'"
@/w/code/l8-locatie.sql
SELECT rezultate FROM mesaje_pnu;
ROLLBACK;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
