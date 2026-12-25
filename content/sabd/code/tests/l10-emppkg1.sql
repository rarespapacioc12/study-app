-- Mesajele Oracle conțin numele schemei: ieșirea se strânge într-un fișier și numele devine STUDENT.
SET TERMOUT OFF LINESIZE 400
SPOOL /tmp/&_USER..txt
COLUMN d400 FORMAT A15
COLUMN d999 FORMAT A15
COLUMN nume FORMAT A20
COLUMN titlu FORMAT A35
COLUMN name FORMAT A20
@/w/code/l10-emppkg1.sql
SHOW ERRORS
SELECT first_name, last_name, job_id, manager_id, salary, commission_pct, department_id FROM emp_pnu WHERE email = 'APOP';
ROLLBACK;
PROMPT Functia privata, apelata din exterior:
BEGIN
  IF emp_pkg_pnu.valid_job_id('IT_PROG') THEN NULL; END IF;
END;
/
SPOOL OFF
SET TERMOUT ON
HOST sed 's/&_USER/STUDENT/g' /tmp/&_USER..txt; rm -f /tmp/&_USER..txt
