-- #region solutie
UPDATE emp_pnu
SET    salary = salary * 1.1
WHERE  employee_id IN (SELECT d.manager_id
                       FROM   dep_pnu d
                       WHERE  d.department_id IN (SELECT department_id
                                                  FROM   emp_pnu
                                                  WHERE  department_id IS NOT NULL
                                                  GROUP  BY department_id
                                                  ORDER  BY COUNT(*) DESC
                                                  FETCH  FIRST 1 ROW WITH TIES));
-- #endregion
