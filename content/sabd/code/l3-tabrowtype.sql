-- #region solutie
DECLARE
  TYPE t_emp IS TABLE OF emp_pnu%ROWTYPE;
  v_emp t_emp := t_emp();
BEGIN
  v_emp.EXTEND;
  SELECT * INTO v_emp(1) FROM emp_pnu WHERE employee_id = 206;
  v_emp(1).employee_id := 400;
  v_emp(1).email       := 'COPIE400';
  INSERT INTO emp_pnu VALUES v_emp(1);
  DBMS_OUTPUT.PUT_LINE(SQL%ROWCOUNT || ' linie inserata: ' || v_emp(1).last_name);
END;
/
SELECT employee_id, last_name, email FROM emp_pnu WHERE last_name = 'Gietz' ORDER BY employee_id;
ROLLBACK;
-- #endregion
