@/w/code/l1-default.sql
SELECT employee_id, last_name, salary FROM emp_pnu WHERE employee_id = (SELECT MAX(employee_id) FROM emp_pnu);
PROMPT == INSERT: coloana omisa primeste DEFAULT; NULL explicit ramane NULL
INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id) VALUES (301, 'Unu', 'UNU', DATE '2006-01-15', 'IT_PROG');
INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id, salary) VALUES (302, 'Doi', 'DOI', DATE '2006-01-15', 'IT_PROG', NULL);
SELECT employee_id, NVL(TO_CHAR(salary), 'NULL') AS salariu FROM emp_pnu WHERE employee_id > 300 ORDER BY 1;
PROMPT == liniile vechi nu se schimba
SELECT COUNT(*) AS cu_1000 FROM emp_pnu WHERE salary = 1000 AND employee_id < 206;
ROLLBACK;
