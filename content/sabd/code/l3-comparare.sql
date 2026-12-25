-- #region solutie
-- nu compileaza: inregistrarile nu se compara direct
DECLARE
  v_a emp_pnu%ROWTYPE;
  v_b emp_pnu%ROWTYPE;
BEGIN
  SELECT * INTO v_a FROM emp_pnu WHERE employee_id = 100;
  v_b := v_a;
  IF v_a = v_b THEN
    DBMS_OUTPUT.PUT_LINE('egale');
  END IF;
END;
/
-- corect: camp cu camp, cu grija la NULL
DECLARE
  v_a emp_pnu%ROWTYPE;
  v_b emp_pnu%ROWTYPE;
BEGIN
  SELECT * INTO v_a FROM emp_pnu WHERE employee_id = 100;
  v_b := v_a;
  IF v_a.employee_id = v_b.employee_id
     AND v_a.last_name = v_b.last_name
     AND (v_a.commission_pct = v_b.commission_pct
          OR (v_a.commission_pct IS NULL AND v_b.commission_pct IS NULL)) THEN
    DBMS_OUTPUT.PUT_LINE('egale pe campurile verificate');
  ELSE
    DBMS_OUTPUT.PUT_LINE('diferite');
  END IF;
END;
/
-- #endregion
