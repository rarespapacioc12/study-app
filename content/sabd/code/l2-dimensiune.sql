-- #region solutie
DECLARE
  v_cod    departments.department_id%TYPE := &p_cod;
  v_exista PLS_INTEGER;
  v_nr     PLS_INTEGER;
BEGIN
  SELECT COUNT(*) INTO v_exista FROM departments WHERE department_id = v_cod;
  IF v_exista = 0 THEN
    DBMS_OUTPUT.PUT_LINE('Departamentul ' || v_cod || ' nu exista');
  ELSE
    SELECT COUNT(*) INTO v_nr FROM employees WHERE department_id = v_cod;
    IF v_nr > 30 THEN
      DBMS_OUTPUT.PUT_LINE('Departamentul ' || v_cod || ' este mare (' || v_nr || ')');
    ELSIF v_nr >= 10 THEN
      DBMS_OUTPUT.PUT_LINE('Departamentul ' || v_cod || ' este mediu (' || v_nr || ')');
    ELSE
      DBMS_OUTPUT.PUT_LINE('Departamentul ' || v_cod || ' este mic (' || v_nr || ')');
    END IF;
  END IF;
END;
/
-- #endregion
