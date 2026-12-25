-- #region solutie
SELECT department_id, ROUND(AVG(salary), 2) AS salariu_mediu, COUNT(*) AS nr
FROM   employees
GROUP  BY department_id
HAVING AVG(salary) > 3000
ORDER  BY department_id;

-- angajatul din grupul fără cod de departament
SELECT employee_id, first_name, last_name, job_id, salary
FROM   employees
WHERE  department_id IS NULL;
-- #endregion
