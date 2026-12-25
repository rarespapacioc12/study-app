-- mesajele de eroare conțin numele schemei, care diferă la fiecare rulare: îl înlocuim cu PNU
SET TERMOUT OFF
SPOOL /tmp/&_USER..txt
PROMPT == 4.3: job_id inexistent
INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id, salary) VALUES (300, 'Ionescu', 'IIONESCU', SYSDATE, 'NIMIC', 5000);
PROMPT == 4.3-4.8
@/w/code/l1-tranzactie.sql
PROMPT == 4.5: doi angajati cu salariul minim, DELETE direct dupa salariu
UPDATE emp_pnu SET salary = 2100 WHERE employee_id = 128;
VARIABLE z NUMBER
DELETE FROM emp_pnu WHERE salary = (SELECT MIN(salary) FROM emp_pnu) RETURNING salary INTO :z;
SELECT COUNT(*) AS linii FROM emp_pnu;
ROLLBACK;
PROMPT == 4.7: cel mai apropiat de medie, fara excluderi
SELECT employee_id, last_name, salary FROM emp_pnu ORDER BY ABS(salary - (SELECT AVG(salary) FROM emp_pnu)), employee_id FETCH FIRST 3 ROWS ONLY;
DELETE FROM emp_pnu WHERE employee_id = 123;
PROMPT == 4.8: tranzactia este inca activa dupa ROLLBACK TO?
INSERT INTO reg_pnu VALUES (9, 'x');
SAVEPOINT a;
DELETE FROM reg_pnu WHERE region_id = 9;
ROLLBACK TO a;
SELECT NVL2(DBMS_TRANSACTION.LOCAL_TRANSACTION_ID, 'da', 'nu') AS activa FROM dual;
ROLLBACK;
SELECT NVL2(DBMS_TRANSACTION.LOCAL_TRANSACTION_ID, 'da', 'nu') AS activa FROM dual;
SPOOL OFF
SET TERMOUT ON
HOST sed 's/(S_[A-Z0-9_]*[.]/(PNU./' /tmp/&_USER..txt; rm /tmp/&_USER..txt
