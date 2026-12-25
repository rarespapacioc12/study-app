-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
COLUMN rezultate FORMAT A40
PROMPT --- 50
DEFINE p_dep = 50
@/w/code/l8-salminim.sql
SELECT rezultate FROM mesaje_pnu;
ROLLBACK;
PROMPT --- 90
DEFINE p_dep = 90
@/w/code/l8-salminim.sql
SELECT rezultate FROM mesaje_pnu;
ROLLBACK;
PROMPT --- 999
DEFINE p_dep = 999
@/w/code/l8-salminim.sql
SELECT rezultate FROM mesaje_pnu;
ROLLBACK;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
