-- #region solutie
CREATE OR REPLACE TRIGGER check_sal_pnu
  BEFORE INSERT OR UPDATE OF salary, job_id ON emp_pnu
  FOR EACH ROW
  WHEN (NEW.job_id <> 'AD_PRES')
DECLARE
  v_min emp_pnu.salary%TYPE;
  v_max emp_pnu.salary%TYPE;
BEGIN
  SELECT MIN(salary), MAX(salary) INTO v_min, v_max
  FROM   emp_pnu                                  -- tabelul mutating
  WHERE  job_id = :NEW.job_id
  AND    employee_id <> :NEW.employee_id;
  -- fără alți angajați, v_min și v_max sunt NULL și condiția nu este TRUE
  IF :NEW.salary < v_min OR :NEW.salary > v_max THEN
    RAISE_APPLICATION_ERROR(-20330, 'salariul nu este intre ' || v_min || ' si ' || v_max);
  END IF;
END;
/
UPDATE emp_pnu SET salary = 3500 WHERE last_name = 'Stiles';
-- #endregion
