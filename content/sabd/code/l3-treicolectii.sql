-- #region solutie
DECLARE
  TYPE tab_index IS TABLE OF NUMBER INDEX BY BINARY_INTEGER;
  TYPE tab_imbri IS TABLE OF NUMBER;
  TYPE vector    IS VARRAY(15) OF NUMBER;
  v_tab_index tab_index;
  v_tab_imbri tab_imbri;
  v_vector    vector;
  i           PLS_INTEGER;
BEGIN
  v_tab_index(1) := 72;
  v_tab_index(2) := 23;
  v_tab_imbri    := tab_imbri(5, 3, 2, 8, 7);
  v_vector       := vector(1, 2);
  DBMS_OUTPUT.PUT('indexat: ');
  i := v_tab_index.FIRST;
  WHILE i IS NOT NULL LOOP
    DBMS_OUTPUT.PUT(v_tab_index(i) || ' ');
    i := v_tab_index.NEXT(i);
  END LOOP;
  DBMS_OUTPUT.NEW_LINE;
  DBMS_OUTPUT.PUT('imbricat: ');
  FOR k IN 1..v_tab_imbri.COUNT LOOP
    DBMS_OUTPUT.PUT(v_tab_imbri(k) || ' ');
  END LOOP;
  DBMS_OUTPUT.NEW_LINE;
  DBMS_OUTPUT.PUT('vector: ');
  FOR k IN 1..v_vector.COUNT LOOP
    DBMS_OUTPUT.PUT(v_vector(k) || ' ');
  END LOOP;
  DBMS_OUTPUT.NEW_LINE;
END;
/
-- #endregion
