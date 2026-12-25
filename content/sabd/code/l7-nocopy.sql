-- Lab 7, 5.6 (*): IN OUT cu si fara NOCOPY
-- #region solutie
DECLARE
  TYPE t_tab IS TABLE OF NUMBER;
  v_tab    t_tab := t_tab();
  v_t0     PLS_INTEGER;
  v_copie  PLS_INTEGER;
  v_nocopy PLS_INTEGER;

  PROCEDURE cu_copie(p_t IN OUT t_tab) IS
  BEGIN
    p_t(1) := 1;
  END;
  PROCEDURE fara_copie(p_t IN OUT NOCOPY t_tab) IS
  BEGIN
    p_t(1) := 1;
  END;
  PROCEDURE esec_copie(p_t IN OUT t_tab) IS
  BEGIN
    p_t(1) := -1;
    RAISE VALUE_ERROR;
  END;
  PROCEDURE esec_nocopy(p_t IN OUT NOCOPY t_tab) IS
  BEGIN
    p_t(1) := -1;
    RAISE VALUE_ERROR;
  END;
BEGIN
  v_tab.EXTEND(500000);
  FOR i IN 1..v_tab.COUNT LOOP v_tab(i) := i; END LOOP;

  v_t0 := DBMS_UTILITY.GET_TIME;
  FOR i IN 1..200 LOOP cu_copie(v_tab); END LOOP;
  v_copie := DBMS_UTILITY.GET_TIME - v_t0;
  v_t0 := DBMS_UTILITY.GET_TIME;
  FOR i IN 1..200 LOOP fara_copie(v_tab); END LOOP;
  v_nocopy := DBMS_UTILITY.GET_TIME - v_t0;
  -- pentru timpi: PUT_LINE(v_copie || ' ' || v_nocopy), in sutimi de secunda
  DBMS_OUTPUT.PUT_LINE('NOCOPY mai rapid: ' || CASE WHEN v_nocopy < v_copie THEN 'da' ELSE 'nu' END);

  BEGIN
    esec_copie(v_tab);
  EXCEPTION WHEN VALUE_ERROR THEN
    DBMS_OUTPUT.PUT_LINE('Exceptie, fara NOCOPY: primul element = ' || v_tab(1));
  END;
  BEGIN
    esec_nocopy(v_tab);
  EXCEPTION WHEN VALUE_ERROR THEN
    DBMS_OUTPUT.PUT_LINE('Exceptie, cu NOCOPY: primul element = ' || v_tab(1));
  END;
END;
/
-- #endregion
