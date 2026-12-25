-- Lab 6, 3.3: coloana de tip cursor intr-o cerere rulata direct
-- #region solutie
SELECT d.department_name,
       CURSOR(SELECT e.last_name, e.salary FROM employees e
              WHERE e.department_id = d.department_id ORDER BY e.last_name) AS angajati
FROM   departments d
WHERE  d.department_id BETWEEN 10 AND 30
ORDER  BY d.department_id;
-- #endregion
