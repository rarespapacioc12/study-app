-- #region solutie
DECLARE
  v_n    PLS_INTEGER := &p_n;
  v_prim BOOLEAN;
BEGIN
  FOR i IN 2..v_n LOOP
    v_prim := TRUE;
    FOR d IN 2..TRUNC(SQRT(i)) LOOP
      IF MOD(i, d) = 0 THEN
        v_prim := FALSE;
        EXIT;
      END IF;
    END LOOP;
    IF v_prim THEN
      DBMS_OUTPUT.PUT(i || ' ');
    END IF;
  END LOOP;
  DBMS_OUTPUT.NEW_LINE;
END;
/
-- #endregion
