-- Lab 6, 4.3: FETCH ... BULK COLLECT ... LIMIT dintr-o variabila cursor
-- #region solutie
DECLARE
  TYPE t_emp IS TABLE OF employees%ROWTYPE;
  v_emp t_emp;
  v_c   SYS_REFCURSOR;
  v_lot PLS_INTEGER := 0;
BEGIN
  OPEN v_c FOR SELECT * FROM employees ORDER BY employee_id;
  LOOP
    FETCH v_c BULK COLLECT INTO v_emp LIMIT 25;
    EXIT WHEN v_emp.COUNT = 0;            -- nu %NOTFOUND: ar pierde ultimul lot, incomplet
    v_lot := v_lot + 1;
    DBMS_OUTPUT.PUT_LINE('Lotul ' || v_lot || ': ' || v_emp.COUNT || ' linii');
  END LOOP;
  CLOSE v_c;
END;
/
-- #endregion
