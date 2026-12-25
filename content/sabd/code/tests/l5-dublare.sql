@/w/code/l5-dublare.sql
SELECT COUNT(*) AS modificati FROM emp_pnu p JOIN employees e ON e.employee_id = p.employee_id WHERE p.salary = 2 * e.salary;
