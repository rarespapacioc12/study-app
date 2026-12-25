-- #region solutie
-- metoda 1: dublu NOT EXISTS
SELECT e.employee_id
FROM   employees e
WHERE  NOT EXISTS (SELECT 1 FROM projects p
                   WHERE  p.budget = 10000
                   AND    NOT EXISTS (SELECT 1 FROM works_on w
                                      WHERE  w.project_id  = p.project_id
                                      AND    w.employee_id = e.employee_id))
ORDER  BY e.employee_id;

-- metoda 2: numărare
SELECT w.employee_id
FROM   works_on w JOIN projects p ON p.project_id = w.project_id
WHERE  p.budget = 10000
GROUP  BY w.employee_id
HAVING COUNT(DISTINCT w.project_id) = (SELECT COUNT(*) FROM projects WHERE budget = 10000)
ORDER  BY w.employee_id;
-- #endregion
