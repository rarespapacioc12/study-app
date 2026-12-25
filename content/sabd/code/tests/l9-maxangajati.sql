-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
@/w/code/l9-maxangajati.sql
SET FEEDBACK 1
PROMPT --- 5 angajati noi in 50
INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id, department_id)
SELECT 900 + LEVEL, 'T', 'T' || (900 + LEVEL), SYSDATE, 'ST_CLERK', 50 FROM dual CONNECT BY LEVEL <= 5;
ROLLBACK;
PROMPT --- 6 angajati noi in 50
INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id, department_id)
SELECT 900 + LEVEL, 'T', 'T' || (900 + LEVEL), SYSDATE, 'ST_CLERK', 50 FROM dual CONNECT BY LEVEL <= 6;
PROMPT --- mutarea celor din 60
UPDATE emp_pnu SET department_id = 50 WHERE department_id = 60;
ROLLBACK;
PROMPT --- mutarea celor din 60 si 90
UPDATE emp_pnu SET department_id = 50 WHERE department_id IN (60, 90);
SET FEEDBACK OFF
SELECT department_id, COUNT(*) AS nr FROM emp_pnu WHERE department_id IN (50, 60, 90) GROUP BY department_id ORDER BY 1;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
