-- #region solutie
ALTER TABLE emp_pnu ADD CONSTRAINT nn_sal_pnu CHECK (salary IS NOT NULL);

-- verificarea: fără salariu
INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id)
VALUES (301, 'Popescu', 'POPESCU', DATE '2006-01-15', 'IT_PROG');

ALTER TABLE emp_pnu DROP CONSTRAINT nn_sal_pnu;
-- #endregion
