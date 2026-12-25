-- #region solutie
CREATE OR REPLACE TRIGGER tr_limite_job_pnu
  BEFORE UPDATE OF min_salary, max_salary ON jobs_pnu
  FOR EACH ROW
DECLARE
  v_nr NUMBER;
BEGIN
  SELECT COUNT(*) INTO v_nr
  FROM   emp_pnu
  WHERE  job_id = :NEW.job_id
  AND    (salary < :NEW.min_salary OR salary > :NEW.max_salary);
  IF v_nr > 0 THEN
    RAISE_APPLICATION_ERROR(-20310, :NEW.job_id || ': ' || v_nr || ' angajati in afara limitelor '
                            || :NEW.min_salary || '-' || :NEW.max_salary);
  END IF;
END;
/
-- eșuează
UPDATE jobs_pnu SET min_salary = 5000 WHERE job_id = 'IT_PROG';
-- eșuează
UPDATE jobs_pnu SET max_salary = 3000 WHERE job_id = 'ST_CLERK';
-- reușește
UPDATE jobs_pnu SET min_salary = 4200 WHERE job_id = 'IT_PROG';
SELECT job_id, min_salary, max_salary FROM jobs_pnu WHERE job_id IN ('IT_PROG', 'ST_CLERK');
ROLLBACK;
DROP TRIGGER tr_limite_job_pnu;
-- #endregion
