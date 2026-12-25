-- Lab 6, 4.2: un bloc deschide cursorul, altul il consuma
-- #region solutie
VARIABLE rc REFCURSOR
BEGIN
  OPEN :rc FOR SELECT last_name, salary FROM employees WHERE department_id = 90 ORDER BY employee_id;
END;
/
DECLARE
  v_nume employees.last_name%TYPE;
  v_sal  employees.salary%TYPE;
BEGIN
  LOOP
    FETCH :rc INTO v_nume, v_sal;
    EXIT WHEN :rc%NOTFOUND;
    DBMS_OUTPUT.PUT_LINE(v_nume || ' ' || v_sal);
  END LOOP;
  CLOSE :rc;
END;
/
-- #endregion
PROMPT Al doilea consum
DECLARE
  v_nume employees.last_name%TYPE;
  v_sal  employees.salary%TYPE;
BEGIN
  FETCH :rc INTO v_nume, v_sal;
EXCEPTION
  WHEN INVALID_CURSOR THEN DBMS_OUTPUT.PUT_LINE('INVALID_CURSOR: cursorul este inchis');
END;
/
