-- #region solutie
-- RANK: egalii primesc același rang, deci pot apărea mai mult de 2 linii
SELECT department_id, last_name, salary, rk
FROM  (SELECT department_id, last_name, salary,
              RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS rk
       FROM   employees)
WHERE  rk <= 2
ORDER  BY department_id, rk, last_name;

-- ROW_NUMBER: numere diferite, deci cel mult 2 linii; employee_id desparte egalii
SELECT department_id, last_name, salary, nr
FROM  (SELECT department_id, last_name, salary,
              ROW_NUMBER() OVER (PARTITION BY department_id ORDER BY salary DESC, employee_id) AS nr
       FROM   employees)
WHERE  nr <= 2
ORDER  BY department_id, nr;
-- #endregion
