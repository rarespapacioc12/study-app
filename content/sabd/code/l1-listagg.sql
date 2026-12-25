COLUMN angajati FORMAT A90
-- #region solutie
SELECT department_id,
       LISTAGG(last_name, ', ') WITHIN GROUP (ORDER BY last_name) AS angajati
FROM   employees
WHERE  department_id IN (10, 20, 30, 40, 60)
GROUP  BY department_id
ORDER  BY department_id;
-- #endregion
