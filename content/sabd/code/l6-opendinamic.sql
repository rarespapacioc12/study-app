-- Lab 6, 2.1: OPEN ... FOR sir USING
-- #region solutie
DECLARE
  v_c      SYS_REFCURSOR;
  v_n      employees.salary%TYPE := &p_n;
  v_nume   employees.last_name%TYPE;
  v_sal    employees.salary%TYPE;
  v_com    employees.commission_pct%TYPE;
  v_cu_com PLS_INTEGER := 0;
BEGIN
  OPEN v_c FOR 'SELECT last_name, salary, commission_pct FROM employees
                WHERE salary > :n ORDER BY salary DESC, last_name' USING v_n;
  LOOP
    FETCH v_c INTO v_nume, v_sal, v_com;
    EXIT WHEN v_c%NOTFOUND;
    IF v_com IS NOT NULL THEN
      v_cu_com := v_cu_com + 1;
      DBMS_OUTPUT.PUT_LINE(v_nume || ' ' || v_sal);
    END IF;
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('Peste ' || v_n || ': ' || v_c%ROWCOUNT || ' angajati, cu comision: ' || v_cu_com);
  CLOSE v_c;
END;
/
-- #endregion
