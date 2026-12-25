-- mesajele de eroare conțin numele schemei, care diferă la fiecare rulare: îl înlocuim cu PNU
SET TERMOUT OFF
SPOOL /tmp/&_USER..txt
@/w/code/l1-checknull.sql
PROMPT == dupa eliminare, aceeasi linie trece (CHECK salary > 0 accepta NULL)
INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id) VALUES (301, 'Popescu', 'POPESCU', DATE '2006-01-15', 'IT_PROG');
SELECT COUNT(*) AS fara_salariu FROM emp_pnu WHERE salary IS NULL;
PROMPT == ALTER TABLE a facut COMMIT, deci ROLLBACK nu mai anuleaza
ALTER TABLE emp_pnu ADD CONSTRAINT nn_mail_pnu CHECK (email IS NOT NULL);
ROLLBACK;
SELECT COUNT(*) AS fara_salariu FROM emp_pnu WHERE salary IS NULL;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/(S_[A-Z0-9_]*[.]/(PNU./' /tmp/&_USER..txt; rm /tmp/&_USER..txt
