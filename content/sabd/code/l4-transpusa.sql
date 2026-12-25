-- #region solutie
DECLARE
  TYPE t_linie   IS TABLE OF NUMBER;
  TYPE t_matrice IS TABLE OF t_linie;
  v_n PLS_INTEGER := &p_n;
  v_a t_matrice := t_matrice();
  v_t t_matrice := t_matrice();
  PROCEDURE p_afiseaza(p_titlu VARCHAR2, p_m t_matrice) IS
  BEGIN
    DBMS_OUTPUT.PUT_LINE(p_titlu);
    FOR i IN 1..p_m.COUNT LOOP
      FOR j IN 1..p_m(i).COUNT LOOP
        DBMS_OUTPUT.PUT(LPAD(p_m(i)(j), 4));
      END LOOP;
      DBMS_OUTPUT.NEW_LINE;
    END LOOP;
  END;
BEGIN
  v_a.EXTEND(v_n);
  v_t.EXTEND(v_n);
  FOR i IN 1..v_n LOOP                   -- întâi toate liniile, apoi valorile
    v_a(i) := t_linie();  v_a(i).EXTEND(v_n);
    v_t(i) := t_linie();  v_t(i).EXTEND(v_n);
  END LOOP;
  FOR i IN 1..v_n LOOP
    FOR j IN 1..v_n LOOP
      v_a(i)(j) := (i - 1) * v_n + j;
      v_t(j)(i) := v_a(i)(j);            -- linia devine coloană
    END LOOP;
  END LOOP;
  p_afiseaza('Matricea', v_a);
  p_afiseaza('Transpusa', v_t);
END;
/
-- #endregion
