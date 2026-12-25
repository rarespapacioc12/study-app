-- #region solutie
DECLARE
  TYPE t_frecv IS TABLE OF PLS_INTEGER INDEX BY VARCHAR2(1);
  v_frecv t_frecv;
  v_c     VARCHAR2(1);
  v_max   VARCHAR2(1);
BEGIN
  FOR r IN (SELECT UPPER(last_name) AS nume FROM employees) LOOP
    FOR i IN 1..LENGTH(r.nume) LOOP
      v_c := SUBSTR(r.nume, i, 1);
      IF v_c BETWEEN 'A' AND 'Z' THEN        -- sarim peste spatii
        IF v_frecv.EXISTS(v_c) THEN
          v_frecv(v_c) := v_frecv(v_c) + 1;
        ELSE
          v_frecv(v_c) := 1;
        END IF;
      END IF;
    END LOOP;
  END LOOP;
  -- de cinci ori: gasim maximul, il afisam, il stergem
  FOR k IN 1..5 LOOP
    v_c   := v_frecv.FIRST;
    v_max := v_c;
    WHILE v_c IS NOT NULL LOOP
      IF v_frecv(v_c) > v_frecv(v_max) THEN
        v_max := v_c;
      END IF;
      v_c := v_frecv.NEXT(v_c);
    END LOOP;
    DBMS_OUTPUT.PUT_LINE(v_max || ': ' || v_frecv(v_max));
    v_frecv.DELETE(v_max);
  END LOOP;
END;
/
-- #endregion
