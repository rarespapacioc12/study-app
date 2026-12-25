-- #region solutie
SELECT d.department_name, c.country_name, COUNT(*) AS nr_angajati
FROM   employees e
       JOIN departments d ON d.department_id = e.department_id
       JOIN locations   l ON l.location_id   = d.location_id
       JOIN countries   c ON c.country_id    = l.country_id
GROUP  BY d.department_id, d.department_name, c.country_name
HAVING COUNT(*) = (SELECT MAX(COUNT(*))
                   FROM   employees
                   WHERE  department_id IS NOT NULL
                   GROUP  BY department_id);
-- #endregion
