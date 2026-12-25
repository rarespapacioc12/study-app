-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
@/w/code/l8-goto.sql
COLUMN rezultate FORMAT A40
SELECT rezultate FROM mesaje_pnu;
SELECT last_name, salary, commission_pct FROM emp_pnu WHERE hire_date = (SELECT MIN(hire_date) FROM emp_pnu);
ROLLBACK;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
