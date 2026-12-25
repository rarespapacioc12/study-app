-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
DEFINE p_nume = Sales
@/w/code/l8-stergere.sql
DEFINE p_nume = Contracting
@/w/code/l8-stergere.sql
DEFINE p_nume = xyz
@/w/code/l8-stergere.sql
SELECT COUNT(*) AS departamente FROM dep_pnu;
ROLLBACK;
SELECT COUNT(*) AS dupa_rollback FROM dep_pnu;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
