-- #region solutie
DECLARE
  TYPE t_idx IS TABLE OF PLS_INTEGER INDEX BY PLS_INTEGER;
  TYPE t_imb IS TABLE OF PLS_INTEGER;
  TYPE t_vec IS VARRAY(100) OF PLS_INTEGER;
  v_idx t_idx;
  v_imb t_imb := t_imb();
  v_vec t_vec := t_vec();
  v_aux t_vec := t_vec();
  i     PLS_INTEGER;
BEGIN
  -- popularea: FOR, WHILE, LOOP
  FOR k IN 1..100 LOOP
    v_idx(k) := k;
  END LOOP;
  i := 1;
  WHILE i <= 100 LOOP
    v_imb.EXTEND;
    v_imb(i) := i;
    i := i + 1;
  END LOOP;
  i := 1;
  LOOP
    v_vec.EXTEND;
    v_vec(i) := i;
    i := i + 1;
    EXIT WHEN i > 100;
  END LOOP;
  -- stergerea numerelor impare
  FOR k IN 1..100 LOOP
    IF MOD(k, 2) = 1 THEN
      v_idx.DELETE(k);
      v_imb.DELETE(k);
    END IF;
  END LOOP;
  -- vectorul se reconstruieste
  FOR k IN 1..v_vec.COUNT LOOP
    IF MOD(v_vec(k), 2) = 0 THEN
      v_aux.EXTEND;
      v_aux(v_aux.LAST) := v_vec(k);
    END IF;
  END LOOP;
  v_vec := v_aux;
  DBMS_OUTPUT.PUT_LINE('indexat:  COUNT ' || v_idx.COUNT || ', LAST ' || v_idx.LAST);
  DBMS_OUTPUT.PUT_LINE('imbricat: COUNT ' || v_imb.COUNT || ', LAST ' || v_imb.LAST);
  DBMS_OUTPUT.PUT_LINE('vector:   COUNT ' || v_vec.COUNT || ', LAST ' || v_vec.LAST);
  -- parcurgerea inainte si inapoi
  i := v_idx.FIRST;
  WHILE i IS NOT NULL LOOP
    DBMS_OUTPUT.PUT(v_idx(i) || ' ');
    i := v_idx.NEXT(i);
  END LOOP;
  DBMS_OUTPUT.NEW_LINE;
  i := v_idx.LAST;
  WHILE i IS NOT NULL LOOP
    DBMS_OUTPUT.PUT(v_idx(i) || ' ');
    i := v_idx.PRIOR(i);
  END LOOP;
  DBMS_OUTPUT.NEW_LINE;
  i := v_imb.FIRST;
  WHILE i IS NOT NULL LOOP
    DBMS_OUTPUT.PUT(v_imb(i) || ' ');
    i := v_imb.NEXT(i);
  END LOOP;
  DBMS_OUTPUT.NEW_LINE;
  i := v_imb.LAST;
  WHILE i IS NOT NULL LOOP
    DBMS_OUTPUT.PUT(v_imb(i) || ' ');
    i := v_imb.PRIOR(i);
  END LOOP;
  DBMS_OUTPUT.NEW_LINE;
  -- vectorul este dens: ajunge FOR
  FOR k IN 1..v_vec.COUNT LOOP
    DBMS_OUTPUT.PUT(v_vec(k) || ' ');
  END LOOP;
  DBMS_OUTPUT.NEW_LINE;
  FOR k IN REVERSE 1..v_vec.COUNT LOOP
    DBMS_OUTPUT.PUT(v_vec(k) || ' ');
  END LOOP;
  DBMS_OUTPUT.NEW_LINE;
END;
/
-- #endregion
