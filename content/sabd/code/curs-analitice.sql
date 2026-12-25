-- #region solutie
SELECT last_name, hire_date, salary,
       LAG(salary)  OVER (ORDER BY hire_date, employee_id) AS precedent,
       LEAD(salary) OVER (ORDER BY hire_date, employee_id) AS urmator,
       SUM(salary)  OVER (ORDER BY hire_date, employee_id) AS cumulat,
       SUM(salary)  OVER ()                                AS total
FROM   employees
WHERE  department_id = 60
ORDER  BY hire_date, employee_id;
-- #endregion
