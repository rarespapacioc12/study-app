-- #region solutie
SELECT e.employee_id, e.last_name, COUNT(*) AS proiecte_nelivrate
FROM   employees e
       JOIN works_on w ON w.employee_id = e.employee_id
       JOIN projects p ON p.project_id  = w.project_id
WHERE  p.delivery_date > p.deadline
GROUP  BY e.employee_id, e.last_name
HAVING COUNT(*) >= 2
ORDER  BY e.employee_id;
-- #endregion
