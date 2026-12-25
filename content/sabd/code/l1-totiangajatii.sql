-- #region solutie
SELECT e.employee_id, w.project_id
FROM   employees e
       LEFT JOIN works_on w ON w.employee_id = e.employee_id
ORDER  BY e.employee_id, w.project_id;
-- #endregion
