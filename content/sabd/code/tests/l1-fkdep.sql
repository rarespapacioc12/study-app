-- mesajele de eroare conțin numele schemei, care diferă la fiecare rulare: îl înlocuim cu PNU
SET TERMOUT OFF
SPOOL /tmp/&_USER..txt
@/w/code/l1-fkdep.sql
SELECT COUNT(*) AS linii_301 FROM emp_pnu WHERE employee_id = 301;
PROMPT == department_id NULL trece de cheia externa
INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id, salary, department_id) VALUES (301, 'Popescu', 'POPESCU', DATE '2006-01-15', 'IT_PROG', 5000, NULL);
SELECT COUNT(*) AS linii_301 FROM emp_pnu WHERE employee_id = 301;
ROLLBACK;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/(S_[A-Z0-9_]*[.]/(PNU./' /tmp/&_USER..txt; rm /tmp/&_USER..txt
