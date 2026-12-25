-- #region solutie
INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id, salary, department_id)
VALUES (301, 'Popescu', 'POPESCU', DATE '2006-01-15', 'IT_PROG', 5000, 999);

ROLLBACK;
-- #endregion
