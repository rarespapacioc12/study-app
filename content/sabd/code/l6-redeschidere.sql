-- Lab 6, 1.3: redeschiderea unei variabile cursor fara CLOSE
-- #region solutie
DECLARE
  v_c    SYS_REFCURSOR;
  v_nume employees.last_name%TYPE;
BEGIN
  OPEN v_c FOR SELECT last_name FROM employees WHERE department_id = 90 ORDER BY employee_id;
  FETCH v_c INTO v_nume;
  DBMS_OUTPUT.PUT_LINE('Dep. 90: ' || v_nume || ', ROWCOUNT = ' || v_c%ROWCOUNT);

  OPEN v_c FOR SELECT last_name FROM employees WHERE department_id = 60 ORDER BY employee_id;
  DBMS_OUTPUT.PUT_LINE('Dupa redeschidere: ROWCOUNT = ' || v_c%ROWCOUNT);
  FETCH v_c INTO v_nume;
  DBMS_OUTPUT.PUT_LINE('Dep. 60: ' || v_nume || ', ROWCOUNT = ' || v_c%ROWCOUNT);

  CLOSE v_c;
  DBMS_OUTPUT.PUT_LINE('ISOPEN = ' || CASE WHEN v_c%ISOPEN THEN 'TRUE' ELSE 'FALSE' END);
END;
/
-- #endregion
