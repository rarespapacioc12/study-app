-- #region solutie
SELECT e.employee_id, e.first_name, e.last_name, e.job_id, e.salary, e.department_id
FROM   employees e
WHERE  (SELECT COUNT(*) FROM projects p WHERE p.project_manager = e.employee_id) = 2
ORDER  BY e.employee_id;
-- #endregion
