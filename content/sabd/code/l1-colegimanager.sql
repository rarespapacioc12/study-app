-- #region solutie
-- a) în același departament cu cel puțin un manager de proiect
SELECT e.employee_id, e.last_name, e.department_id
FROM   employees e
WHERE  EXISTS (SELECT 1
               FROM   projects p JOIN employees m ON m.employee_id = p.project_manager
               WHERE  m.department_id = e.department_id)
ORDER  BY e.employee_id;

-- b) în departament cu niciun manager de proiect
SELECT e.employee_id, e.last_name, e.department_id
FROM   employees e
WHERE  NOT EXISTS (SELECT 1
                   FROM   projects p JOIN employees m ON m.employee_id = p.project_manager
                   WHERE  m.department_id = e.department_id)
ORDER  BY e.employee_id;
-- #endregion
