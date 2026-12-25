-- #region solutie
CREATE OR REPLACE TRIGGER tr_comision_pnu
  BEFORE INSERT OR UPDATE OF salary ON emp_pnu
  FOR EACH ROW
  WHEN (NEW.job_id = 'SA_REP')
BEGIN
  :NEW.commission_pct := CASE
                           WHEN :NEW.salary < 7000   THEN 0.10
                           WHEN :NEW.salary <= 10000 THEN 0.15
                           ELSE 0.20
                         END;
END;
/
UPDATE emp_pnu SET salary = 6500 WHERE employee_id = 173;
SELECT salary, commission_pct FROM emp_pnu WHERE employee_id = 173;
UPDATE emp_pnu SET salary = 8000 WHERE employee_id = 173;
SELECT salary, commission_pct FROM emp_pnu WHERE employee_id = 173;
UPDATE emp_pnu SET salary = 10500 WHERE employee_id = 173;
SELECT salary, commission_pct FROM emp_pnu WHERE employee_id = 173;
ROLLBACK;
DROP TRIGGER tr_comision_pnu;
-- Același trigger ca AFTER ROW: nu se creează
CREATE OR REPLACE TRIGGER tr_comision2_pnu
  AFTER INSERT OR UPDATE OF salary ON emp_pnu
  FOR EACH ROW
  WHEN (NEW.job_id = 'SA_REP')
BEGIN
  :NEW.commission_pct := 0.10;
END;
/
-- #endregion
