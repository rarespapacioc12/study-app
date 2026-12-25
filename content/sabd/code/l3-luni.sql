-- #region solutie
DECLARE
  TYPE t_luni IS VARRAY(12) OF VARCHAR2(12);
  v_luni t_luni := t_luni('ianuarie', 'februarie', 'martie', 'aprilie');
BEGIN
  v_luni.EXTEND(3);
  v_luni(5) := 'mai';
  v_luni(6) := 'iunie';
  v_luni(7) := 'iulie';
  DBMS_OUTPUT.PUT_LINE('COUNT ' || v_luni.COUNT || ', LIMIT ' || v_luni.LIMIT);
  v_luni.TRIM(2);
  DBMS_OUTPUT.PUT_LINE('dupa TRIM(2): COUNT ' || v_luni.COUNT || ', ultima ' || v_luni(v_luni.LAST));
  -- eliminam elementul 3: mutam restul spre stanga, apoi TRIM
  FOR i IN 3..v_luni.COUNT - 1 LOOP
    v_luni(i) := v_luni(i + 1);
  END LOOP;
  v_luni.TRIM;
  FOR i IN 1..v_luni.COUNT LOOP
    DBMS_OUTPUT.PUT(v_luni(i) || ' ');
  END LOOP;
  DBMS_OUTPUT.NEW_LINE;
END;
/
-- #endregion
