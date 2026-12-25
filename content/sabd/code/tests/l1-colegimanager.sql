@/w/code/l1-colegimanager.sql
PROMPT == acelasi lucru cu NOT IN: se pierde angajatul cu department_id NULL
SELECT COUNT(*) AS linii FROM employees WHERE department_id NOT IN
 (SELECT m.department_id FROM projects p JOIN employees m ON m.employee_id = p.project_manager);
PROMPT == managerul 145 mutat pe departament NULL (pe copie): NOT IN, apoi NOT EXISTS
UPDATE emp_pnu SET department_id = NULL WHERE employee_id = 145;
SELECT COUNT(*) AS not_in FROM emp_pnu WHERE department_id NOT IN
 (SELECT m.department_id FROM projects p JOIN emp_pnu m ON m.employee_id = p.project_manager);
SELECT COUNT(*) AS not_exists FROM emp_pnu e WHERE NOT EXISTS
 (SELECT 1 FROM projects p JOIN emp_pnu m ON m.employee_id = p.project_manager WHERE m.department_id = e.department_id);
ROLLBACK;
