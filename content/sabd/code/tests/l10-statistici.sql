-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
COLUMN d400 FORMAT A15
COLUMN d999 FORMAT A15
COLUMN nume FORMAT A20
COLUMN titlu FORMAT A35
COLUMN name FORMAT A20
@/w/code/l10-statistici.sql
SELECT job_id, ROUND(AVG(salary), 2) AS medie FROM emp_pnu WHERE job_id IN ('ST_CLERK', 'SH_CLERK', 'ST_MAN') GROUP BY job_id ORDER BY 1;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
