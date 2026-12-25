-- #region solutie
ALTER TABLE emp_pnu MODIFY (salary DEFAULT 1000);

UPDATE emp_pnu
SET    salary = DEFAULT
WHERE  employee_id = (SELECT MAX(employee_id) FROM emp_pnu);
-- #endregion
