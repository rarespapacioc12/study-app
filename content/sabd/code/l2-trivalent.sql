-- #region solutie
DECLARE
  v_a NUMBER;
  v_b NUMBER := 5;
BEGIN
  IF v_a = v_a THEN
    DBMS_OUTPUT.PUT_LINE('1. v_a = v_a: THEN');
  ELSE
    DBMS_OUTPUT.PUT_LINE('1. v_a = v_a: ELSE');
  END IF;
  IF NOT (v_a = v_b) THEN
    DBMS_OUTPUT.PUT_LINE('2. NOT (v_a = v_b): THEN');
  ELSE
    DBMS_OUTPUT.PUT_LINE('2. NOT (v_a = v_b): ELSE');
  END IF;
  IF v_a IS NULL THEN
    DBMS_OUTPUT.PUT_LINE('3. v_a IS NULL: THEN');
  ELSE
    DBMS_OUTPUT.PUT_LINE('3. v_a IS NULL: ELSE');
  END IF;
  DBMS_OUTPUT.PUT_LINE('[' || v_a || 'x]');
END;
/
-- #endregion
