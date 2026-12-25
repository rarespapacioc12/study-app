-- #region solutie
CREATE OR REPLACE TRIGGER tr_sal_job_pnu
  BEFORE INSERT OR UPDATE OF salary, job_id ON emp_pnu
  FOR EACH ROW
  WHEN (NEW.job_id NOT IN ('AD_PRES', 'AD_VP'))
BEGIN
  IF :NEW.salary > 15000 THEN
    RAISE_APPLICATION_ERROR(-20210, 'angajatul ' || :NEW.employee_id || ' (' || :NEW.job_id
                            || ') nu poate castiga mai mult de 15000');
  END IF;
END;
/
-- reușește
UPDATE emp_pnu SET salary = 20000 WHERE employee_id = 101;
-- eșuează
UPDATE emp_pnu SET salary = 16000 WHERE employee_id = 145;
-- eșuează
UPDATE emp_pnu SET job_id = 'IT_PROG', salary = 16000 WHERE employee_id = 101;
-- eșuează în întregime
UPDATE emp_pnu SET salary = salary * 2 WHERE department_id = 80;
SELECT employee_id, job_id, salary FROM emp_pnu WHERE employee_id IN (101, 145);
ROLLBACK;
DROP TRIGGER tr_sal_job_pnu;
-- #endregion
