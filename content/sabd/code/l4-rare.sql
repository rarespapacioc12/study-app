-- #region solutie
DECLARE
  TYPE t_coduri  IS TABLE OF emp_pnu.employee_id%TYPE;
  TYPE t_pozitii IS TABLE OF PLS_INTEGER;
  v_coduri  t_coduri  := t_coduri(100, 101, 102, 103, 104);
  v_pozitii t_pozitii := t_pozitii(1, 5);            -- pozițiile dorite din v_coduri
BEGIN
  v_coduri.DELETE(2);
  v_coduri.DELETE(4);
  BEGIN
    FORALL i IN 1..v_coduri.LAST
      UPDATE emp_pnu SET salary = salary + 100 WHERE employee_id = v_coduri(i);
  EXCEPTION
    WHEN OTHERS THEN
      DBMS_OUTPUT.PUT_LINE(SQLERRM);
      ROLLBACK;                                      -- iterația 1 se executase
  END;
  FORALL i IN INDICES OF v_coduri
    UPDATE emp_pnu SET salary = salary + 100 WHERE employee_id = v_coduri(i);
  DBMS_OUTPUT.PUT_LINE('INDICES OF: ' || SQL%ROWCOUNT || ' linii');
  ROLLBACK;
  FORALL i IN VALUES OF v_pozitii
    UPDATE emp_pnu SET salary = salary + 100 WHERE employee_id = v_coduri(i);
  DBMS_OUTPUT.PUT_LINE('VALUES OF: ' || SQL%ROWCOUNT || ' linii');
  ROLLBACK;
END;
/
-- #endregion
