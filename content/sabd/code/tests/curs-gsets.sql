COLUMN departament FORMAT A11
@/w/code/curs-gsets.sql
PROMPT == acelasi lucru cu UNION ALL: diferente
SELECT COUNT(*) AS diferente FROM (
 (SELECT department_id, job_id, SUM(salary) s FROM employees WHERE department_id IN (20, 90, 110) GROUP BY GROUPING SETS ((department_id), (job_id), ()))
 MINUS
 (SELECT department_id, NULL, SUM(salary) FROM employees WHERE department_id IN (20, 90, 110) GROUP BY department_id UNION ALL
  SELECT NULL, job_id, SUM(salary) FROM employees WHERE department_id IN (20, 90, 110) GROUP BY job_id UNION ALL
  SELECT NULL, NULL, SUM(salary) FROM employees WHERE department_id IN (20, 90, 110)));
