-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
SELECT job_id, MIN(salary), MAX(salary) FROM emp_pnu WHERE job_id IN ('IT_PROG', 'ST_CLERK') GROUP BY job_id ORDER BY job_id;
@/w/code/l9-limite.sql
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
