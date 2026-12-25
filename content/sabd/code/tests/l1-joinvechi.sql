@/w/code/l1-joinvechi.sql
PROMPT == planurile pentru 3.1 si 3.3 a
EXPLAIN PLAN SET STATEMENT_ID = 'a1' FOR SELECT e.employee_id, e.last_name, COUNT(*) FROM employees e JOIN works_on w ON w.employee_id = e.employee_id JOIN projects p ON p.project_id = w.project_id WHERE p.delivery_date > p.deadline GROUP BY e.employee_id, e.last_name HAVING COUNT(*) >= 2;
EXPLAIN PLAN SET STATEMENT_ID = 'v1' FOR SELECT e.employee_id, e.last_name, COUNT(*) FROM employees e, works_on w, projects p WHERE w.employee_id = e.employee_id AND p.project_id = w.project_id AND p.delivery_date > p.deadline GROUP BY e.employee_id, e.last_name HAVING COUNT(*) >= 2;
EXPLAIN PLAN SET STATEMENT_ID = 'a3' FOR SELECT e.employee_id FROM employees e WHERE EXISTS (SELECT 1 FROM projects p JOIN employees m ON m.employee_id = p.project_manager WHERE m.department_id = e.department_id);
EXPLAIN PLAN SET STATEMENT_ID = 'v3' FOR SELECT e.employee_id FROM employees e WHERE EXISTS (SELECT 1 FROM projects p, employees m WHERE m.employee_id = p.project_manager AND m.department_id = e.department_id);
SELECT CASE WHEN COUNT(*) = 0 THEN 'da' ELSE 'nu' END AS acelasi_plan_31 FROM (SELECT id, operation, options, object_name FROM plan_table WHERE statement_id = 'a1' MINUS SELECT id, operation, options, object_name FROM plan_table WHERE statement_id = 'v1');
SELECT CASE WHEN COUNT(*) = 0 THEN 'da' ELSE 'nu' END AS acelasi_plan_33 FROM (SELECT id, operation, options, object_name FROM plan_table WHERE statement_id = 'a3' MINUS SELECT id, operation, options, object_name FROM plan_table WHERE statement_id = 'v3');
SELECT COUNT(DISTINCT statement_id) AS planuri FROM plan_table;
