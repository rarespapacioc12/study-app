-- #region solutie
SELECT e.employee_id, e.last_name
FROM   employees e
WHERE  NOT EXISTS (SELECT 1 FROM projects p
                   WHERE  p.start_date >= DATE '2006-01-01'
                   AND    p.start_date <  DATE '2006-07-01'
                   AND    NOT EXISTS (SELECT 1 FROM works_on w
                                      WHERE  w.project_id  = p.project_id
                                      AND    w.employee_id = e.employee_id))
ORDER  BY e.employee_id;
-- #endregion
