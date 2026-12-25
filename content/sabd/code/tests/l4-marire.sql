SELECT SUM(salary) AS inainte FROM emp_pnu WHERE department_id = 50;
@/w/code/l4-marire.sql
SELECT SUM(salary) AS dupa_rollback, COUNT(*) AS total, COUNT(CASE WHEN salary < 5000 THEN 1 END) AS sub_5000 FROM emp_pnu WHERE department_id = 50;
