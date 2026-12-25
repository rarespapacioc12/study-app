-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
@/w/code/l9-saljob.sql
PROMPT Cati din departamentul 80 ar fi trecut de 15000 si cati nu:
SELECT COUNT(CASE WHEN salary * 2 > 15000 THEN 1 END) AS peste, COUNT(CASE WHEN salary * 2 <= 15000 THEN 1 END) AS sub, SUM(salary) AS total FROM emp_pnu WHERE department_id = 80;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
