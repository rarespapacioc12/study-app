-- #region solutie
DECLARE
  CURSOR c IS SELECT employee_id, last_name FROM emp_pnu ORDER BY employee_id;
  TYPE t_ang IS TABLE OF c%ROWTYPE;
  v     t_ang;
  v_lot PLS_INTEGER := 0;
BEGIN
  OPEN c;
  LOOP
    FETCH c BULK COLLECT INTO v LIMIT 20;
    EXIT WHEN v.COUNT = 0;                 -- nu c%NOTFOUND: s-ar pierde ultimul lot
    v_lot := v_lot + 1;
    DBMS_OUTPUT.PUT_LINE('Lotul ' || v_lot || ': ' || v.COUNT || ' linii, ' ||
      v(v.FIRST).last_name || ' ... ' || v(v.LAST).last_name);
  END LOOP;
  CLOSE c;
  DBMS_OUTPUT.PUT_LINE('Loturi: ' || v_lot);
END;
/
-- #endregion
