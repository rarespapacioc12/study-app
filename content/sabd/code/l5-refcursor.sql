-- #region solutie
DECLARE
  v_c     SYS_REFCURSOR;                       -- variabilă cursor, nelegată de o cerere
  v_text  VARCHAR2(40);
  v_nr    PLS_INTEGER;
  -- același subprogram primește orice cerere cu o coloană text
  PROCEDURE p_numara(p_c SYS_REFCURSOR, p_titlu VARCHAR2) IS
  BEGIN
    v_nr := 0;
    LOOP
      FETCH p_c INTO v_text;
      EXIT WHEN p_c%NOTFOUND;
      v_nr := v_nr + 1;
    END LOOP;
    DBMS_OUTPUT.PUT_LINE(p_titlu || ': ' || v_nr || ' linii');
  END;
BEGIN
  OPEN v_c FOR SELECT last_name FROM employees WHERE department_id = 90;
  p_numara(v_c, 'angajati in 90');
  CLOSE v_c;
  OPEN v_c FOR SELECT department_name FROM departments;       -- altă cerere, aceeași variabilă
  p_numara(v_c, 'departamente');
  CLOSE v_c;
END;
/
-- #endregion
