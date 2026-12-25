-- #region solutie
-- a) greșit: subcererea conține NULL (șeful lui King), deci nu iese nimic
SELECT COUNT(*) AS cu_not_in
FROM   employees
WHERE  employee_id NOT IN (SELECT manager_id FROM employees);

-- b) corect: NOT EXISTS
SELECT COUNT(*) AS cu_not_exists
FROM   employees e
WHERE  NOT EXISTS (SELECT 1 FROM employees s WHERE s.manager_id = e.employee_id);

-- c) corect și NOT IN, dacă scoatem valorile NULL
SELECT COUNT(*) AS not_in_fara_null
FROM   employees
WHERE  employee_id NOT IN (SELECT manager_id FROM employees WHERE manager_id IS NOT NULL);
-- #endregion
