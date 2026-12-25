-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
@/w/code/l9-subordonati.sql
PROMPT Managerii care incalcau regula dinainte:
SELECT manager_id, COUNT(*) AS nr FROM emp_pnu GROUP BY manager_id HAVING COUNT(*) > 10;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
