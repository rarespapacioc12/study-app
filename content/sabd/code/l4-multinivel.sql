-- #region solutie
DECLARE
  TYPE t_numbers      IS TABLE OF NUMBER INDEX BY PLS_INTEGER;
  TYPE t_multinumbers IS TABLE OF t_numbers INDEX BY PLS_INTEGER;
  TYPE t_multivarray  IS VARRAY(5) OF t_numbers;
  TYPE t_multinested  IS TABLE OF t_numbers;
  v_indexat  t_multinumbers;                       -- fără inițializare
  v_vector   t_multivarray := t_multivarray();     -- constructor obligatoriu
  v_imbricat t_multinested := t_multinested();
BEGIN
  FOR i IN 1..3 LOOP
    v_vector.EXTEND;                               -- loc pentru linia i
    v_imbricat.EXTEND;
    FOR j IN 1..4 LOOP
      v_indexat(i)(j)  := i * j;                   -- interiorul este indexat: atribuire directă
      v_vector(i)(j)   := i + j;
      v_imbricat(i)(j) := 10 * i + j;
    END LOOP;
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('Tablou indexat de tablouri indexate');
  FOR i IN 1..v_indexat.COUNT LOOP
    FOR j IN 1..v_indexat(i).COUNT LOOP
      DBMS_OUTPUT.PUT(v_indexat(i)(j) || ' ');
    END LOOP;
    DBMS_OUTPUT.NEW_LINE;
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('Vector de tablouri indexate');
  FOR i IN 1..v_vector.COUNT LOOP
    FOR j IN 1..v_vector(i).COUNT LOOP
      DBMS_OUTPUT.PUT(v_vector(i)(j) || ' ');
    END LOOP;
    DBMS_OUTPUT.NEW_LINE;
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('Tablou imbricat de tablouri indexate');
  FOR i IN 1..v_imbricat.COUNT LOOP
    FOR j IN 1..v_imbricat(i).COUNT LOOP
      DBMS_OUTPUT.PUT(v_imbricat(i)(j) || ' ');
    END LOOP;
    DBMS_OUTPUT.NEW_LINE;
  END LOOP;
END;
/
-- #endregion
