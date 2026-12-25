@/w/code/l1-top5.sql
PROMPT == GRESIT: ROWNUM direct cu ORDER BY (ia 5 linii oarecare, apoi le sorteaza)
SELECT CASE WHEN MIN(salary) < 13500 THEN 'nu' ELSE 'da' END AS sunt_primii_5 FROM
 (SELECT last_name, salary FROM employees WHERE ROWNUM <= 5 ORDER BY salary DESC);
PROMPT == unde se vede WITH TIES: primii 2, fara si cu egali
SELECT COUNT(*) AS rows_only FROM (SELECT salary FROM employees ORDER BY salary DESC FETCH FIRST 2 ROWS ONLY);
SELECT last_name, salary FROM employees ORDER BY salary DESC FETCH FIRST 2 ROWS WITH TIES;
PROMPT == cu employee_id in ORDER BY nu mai exista egali
SELECT COUNT(*) AS linii FROM (SELECT salary FROM employees ORDER BY salary DESC, employee_id FETCH FIRST 2 ROWS WITH TIES);
PROMPT == ROWNUM > 1 nu este niciodata adevarat
SELECT COUNT(*) AS linii FROM employees WHERE ROWNUM > 1;
