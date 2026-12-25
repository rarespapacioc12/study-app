-- Lab 6, 2.5: coloana de sortare aleasa dintr-o lista alba
-- #region solutie
DECLARE
  v_col  VARCHAR2(30) := UPPER(TRIM('&p_col'));
  v_c    SYS_REFCURSOR;
  v_nume emp_pnu.last_name%TYPE;
  v_sal  emp_pnu.salary%TYPE;
  v_data emp_pnu.hire_date%TYPE;
BEGIN
  IF v_col IS NULL OR v_col NOT IN ('LAST_NAME', 'SALARY', 'HIRE_DATE') THEN
    DBMS_OUTPUT.PUT_LINE('Coloana de sortare nepermisa: ' || v_col);
    RETURN;
  END IF;
  OPEN v_c FOR 'SELECT last_name, salary, hire_date FROM emp_pnu
                ORDER BY ' || v_col || ', employee_id FETCH FIRST 3 ROWS ONLY';
  LOOP
    FETCH v_c INTO v_nume, v_sal, v_data;
    EXIT WHEN v_c%NOTFOUND;
    DBMS_OUTPUT.PUT_LINE(RPAD(v_nume, 12) || LPAD(v_sal, 6) || '  ' || TO_CHAR(v_data, 'DD.MM.YYYY'));
  END LOOP;
  CLOSE v_c;
END;
/
-- #endregion
