-- #region solutie
SELECT p.project_id, p.project_name
FROM   projects p
WHERE  NOT EXISTS (SELECT employee_id               -- angajat cu exact 2 linii în istoric
                   FROM   job_history h
                   GROUP  BY h.employee_id
                   HAVING COUNT(*) = 2
                   AND    h.employee_id NOT IN (SELECT w.employee_id   -- care nu a lucrat la p
                                                FROM   works_on w
                                                WHERE  w.project_id = p.project_id))
ORDER  BY p.project_id;
-- #endregion
