-- #region solutie
DECLARE
  v_n    PLS_INTEGER := &p_n;
  v_a    NUMBER := 1;      -- termenul curent
  v_b    NUMBER := 1;      -- termenul urmator
  v_aux  NUMBER;
  v_suma NUMBER := 0;
BEGIN
  FOR i IN 1..v_n LOOP
    DBMS_OUTPUT.PUT(v_a || ' ');
    v_suma := v_suma + v_a;
    v_aux := v_a + v_b;
    v_a := v_b;
    v_b := v_aux;
  END LOOP;
  DBMS_OUTPUT.NEW_LINE;
  DBMS_OUTPUT.PUT_LINE('Suma primilor ' || v_n || ' termeni: ' || v_suma);
END;
/
-- #endregion
