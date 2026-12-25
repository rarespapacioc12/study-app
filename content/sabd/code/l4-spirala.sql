-- #region solutie
DECLARE
  TYPE t_linie   IS TABLE OF employees.employee_id%TYPE;
  TYPE t_matrice IS TABLE OF t_linie;
  v_n       PLS_INTEGER := &p_n;
  v_coduri  t_linie;                  -- primele n * n coduri, în ordine
  v_m       t_matrice := t_matrice();
  v_sus     PLS_INTEGER := 1;         -- marginile zonei neparcurse
  v_stanga  PLS_INTEGER := 1;
  v_jos     PLS_INTEGER := v_n;
  v_dreapta PLS_INTEGER := v_n;
BEGIN
  SELECT employee_id BULK COLLECT INTO v_coduri
  FROM   (SELECT employee_id FROM employees ORDER BY employee_id)
  WHERE  ROWNUM <= v_n * v_n;
  IF v_coduri.COUNT < v_n * v_n THEN
    DBMS_OUTPUT.PUT_LINE('Sunt doar ' || v_coduri.COUNT || ' angajati, prea putini pentru n = ' || v_n);
    RETURN;
  END IF;
  -- construirea matricei pe linii
  FOR i IN 1..v_n LOOP
    v_m.EXTEND;
    v_m(i) := t_linie();
    v_m(i).EXTEND(v_n);
    FOR j IN 1..v_n LOOP
      v_m(i)(j) := v_coduri((i - 1) * v_n + j);
    END LOOP;
  END LOOP;
  -- parcurgerea în spirală
  WHILE v_sus <= v_jos AND v_stanga <= v_dreapta LOOP
    FOR j IN v_stanga..v_dreapta LOOP                -- linia de sus, spre dreapta
      DBMS_OUTPUT.PUT(v_m(v_sus)(j) || ' ');
    END LOOP;
    v_sus := v_sus + 1;
    FOR i IN v_sus..v_jos LOOP                       -- coloana din dreapta, în jos
      DBMS_OUTPUT.PUT(v_m(i)(v_dreapta) || ' ');
    END LOOP;
    v_dreapta := v_dreapta - 1;
    IF v_sus <= v_jos THEN
      FOR j IN REVERSE v_stanga..v_dreapta LOOP      -- linia de jos, spre stânga
        DBMS_OUTPUT.PUT(v_m(v_jos)(j) || ' ');
      END LOOP;
      v_jos := v_jos - 1;
    END IF;
    IF v_stanga <= v_dreapta THEN
      FOR i IN REVERSE v_sus..v_jos LOOP             -- coloana din stânga, în sus
        DBMS_OUTPUT.PUT(v_m(i)(v_stanga) || ' ');
      END LOOP;
      v_stanga := v_stanga + 1;
    END IF;
  END LOOP;
  DBMS_OUTPUT.NEW_LINE;
END;
/
-- #endregion
