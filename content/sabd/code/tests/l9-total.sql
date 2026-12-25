-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
PROMPT Totalurile de la inceput:
SELECT department_id, SUM(salary) AS total FROM emp_pnu WHERE department_id IN (50, 60, 90) GROUP BY department_id ORDER BY 1;
SELECT employee_id, salary, department_id FROM emp_pnu WHERE employee_id IN (107, 141);
@/w/code/l9-total.sql
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
