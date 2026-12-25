-- #region solutie
SELECT e.employee_id, e.last_name
FROM   employees e
WHERE  EXISTS (SELECT 1 FROM works_on w WHERE w.employee_id = e.employee_id)   -- a lucrat la ceva
AND    NOT EXISTS (SELECT 1                                                    -- și la nimic condus de altcineva
                   FROM   works_on w JOIN projects p ON p.project_id = w.project_id
                   WHERE  w.employee_id = e.employee_id
                   AND    (p.project_manager <> 102 OR p.project_manager IS NULL))
ORDER  BY e.employee_id;
-- #endregion
