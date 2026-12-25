-- #region solutie
DECLARE
  TYPE t_nr IS TABLE OF NUMBER INDEX BY PLS_INTEGER;
  v t_nr;
  i PLS_INTEGER;
BEGIN
  FOR k IN 1..20 LOOP
    v(k) := k * k;
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('COUNT ' || v.COUNT || ', FIRST ' || v.FIRST || ', LAST ' || v.LAST);
  v.DELETE(5);
  DBMS_OUTPUT.PUT_LINE('dupa DELETE(5): COUNT ' || v.COUNT || ', LAST ' || v.LAST);
  IF v.EXISTS(5) THEN
    DBMS_OUTPUT.PUT_LINE('5 exista');
  ELSE
    DBMS_OUTPUT.PUT_LINE('5 nu exista');
  END IF;
  v.DELETE(10, 15);
  DBMS_OUTPUT.PUT_LINE('dupa DELETE(10, 15): COUNT ' || v.COUNT);
  i := v.FIRST;
  WHILE i IS NOT NULL LOOP
    DBMS_OUTPUT.PUT(i || ':' || v(i) || ' ');
    i := v.NEXT(i);
  END LOOP;
  DBMS_OUTPUT.NEW_LINE;
  v.DELETE;
  DBMS_OUTPUT.PUT_LINE('dupa DELETE: COUNT ' || v.COUNT);
END;
/
-- #endregion
