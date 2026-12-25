-- #region solutie
DECLARE
  CURSOR c IS SELECT last_name FROM employees WHERE department_id = 90 ORDER BY employee_id;
  v_nume employees.last_name%TYPE;
BEGIN
  BEGIN                                       -- (a) FETCH înainte de OPEN
    FETCH c INTO v_nume;
  EXCEPTION
    WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('(a) ' || SQLERRM);
  END;
  BEGIN                                       -- (b) OPEN de două ori
    OPEN c;
    OPEN c;
  EXCEPTION
    WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('(b) ' || SQLERRM);
  END;
  CLOSE c;                                    -- primul OPEN reușise
  BEGIN                                       -- (c) CLOSE pe un cursor închis
    CLOSE c;
  EXCEPTION
    WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('(c) ' || SQLERRM);
  END;
  BEGIN                                       -- (d) redeschiderea este permisă
    OPEN c;
    FETCH c INTO v_nume;
    DBMS_OUTPUT.PUT_LINE('(d) fara eroare, prima linie: ' || v_nume);
    CLOSE c;
  EXCEPTION
    WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('(d) ' || SQLERRM);
  END;
END;
/
-- #endregion
