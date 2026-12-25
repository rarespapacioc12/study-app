SELECT employee_id, last_name, salary FROM emp_pnu WHERE employee_id = 121;
@/w/code/l1-maresef.sql
SELECT n.employee_id, n.last_name, v.salary AS inainte, n.salary AS dupa
FROM emp_pnu n JOIN employees v ON v.employee_id = n.employee_id WHERE n.salary <> v.salary;
ROLLBACK;
