-- #region solutie
-- nicio linie, dar triggerul la nivel de instrucțiune tot rulează
INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id)
SELECT employee_id, last_name, email, hire_date, job_id
FROM   employees
WHERE  1 = 0;
-- varianta la nivel de linie, pentru comparație
CREATE OR REPLACE TRIGGER tr_program_pnu
  BEFORE INSERT ON emp_pnu
  FOR EACH ROW
BEGIN
  verifica_program_pnu;
END;
/
INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id)
SELECT employee_id, last_name, email, hire_date, job_id
FROM   employees
WHERE  1 = 0;
-- #endregion
