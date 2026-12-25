-- #region solutie
DECLARE
  TYPE t_car IS TABLE OF CHAR(1);
  v_car t_car := t_car('M', 'a', 'd', 'a', 'm', ',', ' ', 'I', '''', 'm', ' ', 'A', 'd', 'a', 'm');
  i     PLS_INTEGER;
  j     PLS_INTEGER;
  v_pal BOOLEAN := TRUE;
BEGIN
  i := v_car.FIRST;
  WHILE i IS NOT NULL LOOP
    DBMS_OUTPUT.PUT(v_car(i));
    i := v_car.NEXT(i);
  END LOOP;
  DBMS_OUTPUT.NEW_LINE;
  i := v_car.LAST;
  WHILE i IS NOT NULL LOOP
    DBMS_OUTPUT.PUT(v_car(i));
    i := v_car.PRIOR(i);
  END LOOP;
  DBMS_OUTPUT.NEW_LINE;
  -- (*) stergem tot ce nu este litera, apoi comparam din doua capete
  FOR k IN 1..v_car.LAST LOOP
    IF UPPER(v_car(k)) NOT BETWEEN 'A' AND 'Z' THEN
      v_car.DELETE(k);
    END IF;
  END LOOP;
  i := v_car.FIRST;
  j := v_car.LAST;
  WHILE i < j LOOP
    IF UPPER(v_car(i)) <> UPPER(v_car(j)) THEN
      v_pal := FALSE;
      EXIT;
    END IF;
    i := v_car.NEXT(i);
    j := v_car.PRIOR(j);
  END LOOP;
  IF v_pal THEN
    DBMS_OUTPUT.PUT_LINE('este palindrom');
  ELSE
    DBMS_OUTPUT.PUT_LINE('nu este palindrom');
  END IF;
END;
/
-- #endregion
