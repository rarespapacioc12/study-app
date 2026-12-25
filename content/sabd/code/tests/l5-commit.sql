@/w/code/l5-commit.sql
SELECT p.employee_id, e.salary AS sal_vechi, p.salary AS sal_nou FROM emp_pnu p JOIN employees e ON e.employee_id = p.employee_id WHERE p.department_id = 60 ORDER BY 1;
