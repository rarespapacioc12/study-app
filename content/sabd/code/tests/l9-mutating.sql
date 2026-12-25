-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
@/w/code/l9-mutating.sql
PROMPT INSERT ... VALUES cu o linie trece de ORA-04091:
INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id, salary) VALUES (901, 'A', 'A901', SYSDATE, 'ST_CLERK', 5000);
INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id, salary) VALUES (901, 'A', 'A901', SYSDATE, 'ST_CLERK', 3000);
SELECT COUNT(*) AS angajati FROM emp_pnu;
ROLLBACK;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
