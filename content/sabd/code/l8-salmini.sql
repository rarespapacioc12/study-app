-- #region solutie
CREATE OR REPLACE TRIGGER sal_mini_pnu
  BEFORE INSERT ON emp_pnu
  FOR EACH ROW
BEGIN
  IF :NEW.salary < 1000 THEN
    RAISE_APPLICATION_ERROR(-20005, 'salariul trebuie sa fie cel putin 1000');
  END IF;
END;
/
DECLARE
  nu_accepta EXCEPTION;
  PRAGMA EXCEPTION_INIT(nu_accepta, -20005);
BEGIN
  INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id, salary)
  VALUES (emp_seq_pnu.NEXTVAL, 'Popescu', 'POPESCU1', SYSDATE, 'IT_PROG', 900);
EXCEPTION
  WHEN nu_accepta THEN
    DBMS_OUTPUT.PUT_LINE(SQLERRM);
END;
/
DROP TRIGGER sal_mini_pnu;
-- #endregion
