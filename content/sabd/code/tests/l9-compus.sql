-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
SELECT MIN(salary), MAX(salary) FROM emp_pnu WHERE job_id = 'ST_CLERK' AND last_name <> 'Stiles';
@/w/code/l9-compus.sql
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
