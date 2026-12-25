-- #region solutie
-- orașele în care lucrează angajați
SELECT l.city AS oras, c.country_name AS tara, COUNT(*) AS nr_angajati
FROM   employees e
       JOIN departments d ON d.department_id = e.department_id
       JOIN locations   l ON l.location_id   = d.location_id
       JOIN countries   c ON c.country_id    = l.country_id
GROUP  BY l.city, c.country_name
ORDER  BY nr_angajati DESC, oras;

-- toate orașele: pornim din locations și numărăm o coloană din employees
SELECT l.city AS oras, c.country_name AS tara, COUNT(e.employee_id) AS nr_angajati
FROM   locations l
       LEFT JOIN countries   c ON c.country_id    = l.country_id
       LEFT JOIN departments d ON d.location_id   = l.location_id
       LEFT JOIN employees   e ON e.department_id = d.department_id
GROUP  BY l.location_id, l.city, c.country_name
ORDER  BY nr_angajati DESC, oras;
-- #endregion
