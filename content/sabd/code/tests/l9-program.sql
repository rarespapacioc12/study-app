-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
@/w/code/l9-program.sql
PROMPT --- in program (toate zilele, orele 0-24)
UPDATE program_pnu SET zile_permise = 'MON,TUE,WED,THU,FRI,SAT,SUN', ora_start = 0, ora_stop = 24;
COMMIT;
INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id) VALUES (901, 'A', 'A901', SYSDATE, 'IT_PROG');
SELECT COUNT(*) AS angajati FROM emp_pnu;
ROLLBACK;
PROMPT --- in afara programului
UPDATE program_pnu SET zile_permise = 'NONE';
COMMIT;
INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id) VALUES (901, 'A', 'A901', SYSDATE, 'IT_PROG');
SELECT COUNT(*) AS angajati FROM emp_pnu;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
