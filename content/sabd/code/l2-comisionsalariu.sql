-- #region solutie
DECLARE
  v_cod     emp_pnu.employee_id%TYPE := &p_cod;
  v_salariu emp_pnu.salary%TYPE;
  v_com     emp_pnu.commission_pct%TYPE;
BEGIN
  SELECT salary INTO v_salariu FROM emp_pnu WHERE employee_id = v_cod;
  IF v_salariu IS NULL THEN
    v_com := 0;
  ELSIF v_salariu < 1000 THEN
    v_com := 0.10;
  ELSIF v_salariu <= 1500 THEN
    v_com := 0.15;
  ELSE
    v_com := 0.20;
  END IF;
  UPDATE emp_pnu SET commission_pct = v_com WHERE employee_id = v_cod;
  DBMS_OUTPUT.PUT_LINE('Angajatul ' || v_cod || ': salariu ' || NVL(TO_CHAR(v_salariu), 'NULL')
                       || ', comision ' || TO_CHAR(v_com, '0.99'));
END;
/
-- #endregion
