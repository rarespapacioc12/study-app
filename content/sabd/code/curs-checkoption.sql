-- #region solutie
CREATE OR REPLACE VIEW viz_dep60_pnu AS
SELECT employee_id, last_name, email, hire_date, job_id, salary, department_id
FROM   emp_pnu
WHERE  department_id = 60
WITH CHECK OPTION CONSTRAINT ck_viz_dep60_pnu;

-- permis
UPDATE viz_dep60_pnu SET salary = salary + 100 WHERE employee_id = 104;
-- ORA-01402: linia ar ieși din vizualizare
UPDATE viz_dep60_pnu SET department_id = 50 WHERE employee_id = 104;
-- #endregion
