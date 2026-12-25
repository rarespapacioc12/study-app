-- #region solutie
DECLARE
  v_salariu emp_pnu.salary%TYPE;
BEGIN
  UPDATE emp_pnu SET salary = salary + 100 WHERE department_id = 90;
  SAVEPOINT s1;
  UPDATE emp_pnu SET salary = salary + 100 WHERE department_id = 90;
  ROLLBACK TO s1;
  SELECT salary INTO v_salariu FROM emp_pnu WHERE employee_id = 100;
  DBMS_OUTPUT.PUT_LINE('dupa ROLLBACK TO s1: ' || v_salariu);
  ROLLBACK;
  SELECT salary INTO v_salariu FROM emp_pnu WHERE employee_id = 100;
  DBMS_OUTPUT.PUT_LINE('dupa ROLLBACK: ' || v_salariu);
END;
/
-- #endregion
