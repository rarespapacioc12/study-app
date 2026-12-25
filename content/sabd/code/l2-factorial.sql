-- #region solutie
-- cele trei bucle, rezultat NUMBER
DECLARE
  v_n    PLS_INTEGER := &p_n;
  v_fact NUMBER;
  i      PLS_INTEGER;
BEGIN
  -- LOOP
  v_fact := 1;
  i := 1;
  LOOP
    EXIT WHEN i > v_n;
    v_fact := v_fact * i;
    i := i + 1;
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('LOOP:  ' || v_n || '! = ' || v_fact);
  -- WHILE
  v_fact := 1;
  i := 1;
  WHILE i <= v_n LOOP
    v_fact := v_fact * i;
    i := i + 1;
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('WHILE: ' || v_n || '! = ' || v_fact);
  -- FOR
  v_fact := 1;
  FOR k IN 1..v_n LOOP
    v_fact := v_fact * k;
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('FOR:   ' || v_n || '! = ' || v_fact);
END;
/
-- rezultat PLS_INTEGER
DECLARE
  v_fact PLS_INTEGER := 1;
BEGIN
  FOR k IN 1..&p_n LOOP
    v_fact := v_fact * k;
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('PLS_INTEGER: ' || v_fact);
END;
/
-- #endregion
