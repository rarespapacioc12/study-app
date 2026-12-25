-- #region solutie
DECLARE
  TYPE NumTab IS TABLE OF NUMBER;
  TYPE t_idx  IS TABLE OF NUMBER INDEX BY PLS_INTEGER;
  v_nr  NumTab := NumTab(5, 3, 2, 8, 7);
  v_idx t_idx;
  i     PLS_INTEGER;
BEGIN
  v_nr.DELETE(2);
  FOR k IN 1..v_nr.LAST LOOP
    IF v_nr.EXISTS(k) THEN
      DBMS_OUTPUT.PUT(k || ':' || v_nr(k) || ' ');
      v_idx(k) := v_nr(k);
    END IF;
  END LOOP;
  DBMS_OUTPUT.NEW_LINE;
  i := v_idx.LAST;
  WHILE i IS NOT NULL LOOP
    DBMS_OUTPUT.PUT(i || ':' || v_idx(i) || ' ');
    i := v_idx.PRIOR(i);
  END LOOP;
  DBMS_OUTPUT.NEW_LINE;
END;
/
-- #endregion
