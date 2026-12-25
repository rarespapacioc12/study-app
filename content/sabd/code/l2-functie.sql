-- #region solutie
DECLARE
  v_x NUMBER := &p_x;
  v_y NUMBER := &p_y;
  v_f NUMBER;
BEGIN
  IF v_y <> 0 THEN
    v_f := v_x / v_y + v_y;
  ELSE
    v_f := v_x * v_x;
  END IF;
  DBMS_OUTPUT.PUT_LINE('f(' || v_x || ', ' || v_y || ') = ' || v_f);
END;
/
-- #endregion
