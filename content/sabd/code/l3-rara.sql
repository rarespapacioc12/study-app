-- #region solutie
DECLARE
  TYPE nr_tab IS TABLE OF NUMBER;
  v nr_tab := nr_tab(10, 20, 30, 40, 50);
  i PLS_INTEGER;
BEGIN
  v.DELETE(2);
  DBMS_OUTPUT.PUT_LINE('COUNT ' || v.COUNT || ', LAST ' || v.LAST);
  BEGIN
    FOR k IN 1..v.COUNT LOOP                -- gresit
      DBMS_OUTPUT.PUT_LINE('gresit ' || k || ': ' || v(k));
    END LOOP;
  EXCEPTION
    WHEN NO_DATA_FOUND THEN DBMS_OUTPUT.PUT_LINE(SQLERRM);
  END;
  i := v.FIRST;                             -- corect
  WHILE i IS NOT NULL LOOP
    DBMS_OUTPUT.PUT_LINE('corect ' || i || ': ' || v(i));
    i := v.NEXT(i);
  END LOOP;
  v.EXTEND;
  DBMS_OUTPUT.PUT_LINE('dupa EXTEND: COUNT ' || v.COUNT || ', LAST ' || v.LAST);
END;
/
-- #endregion
