-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
SET HEADING OFF
PROMPT --- 10000
DEFINE p_val = 10000
@/w/code/l8-nimeni.sql
PROMPT --- 3000
DEFINE p_val = 3000
@/w/code/l8-nimeni.sql
PROMPT --- 100000
DEFINE p_val = 100000
@/w/code/l8-nimeni.sql
SET HEADING ON
PROMPT --- verificare
SELECT salary, COUNT(*) AS ang, COUNT(DISTINCT department_id) AS dep FROM emp_pnu WHERE salary IN (9000, 11000, 2000, 4000) GROUP BY salary ORDER BY salary;
SELECT COUNT(DISTINCT department_id) AS interval_10000 FROM emp_pnu WHERE salary BETWEEN 9000 AND 11000;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
