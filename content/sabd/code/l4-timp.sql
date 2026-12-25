-- #region solutie
DECLARE
  c_n CONSTANT PLS_INTEGER := 20000;
  TYPE t_linii IS TABLE OF temp_table_pnu%ROWTYPE INDEX BY PLS_INTEGER;
  v_linii    t_linii;
  v_start    NUMBER;
  v_t_for    NUMBER;                       -- sutimi de secundă
  v_t_forall NUMBER;
BEGIN
  FOR i IN 1..c_n LOOP
    v_linii(i).id   := i;
    v_linii(i).text := 'Linia ' || i;
  END LOOP;
  v_start := DBMS_UTILITY.GET_TIME;
  FOR i IN 1..c_n LOOP                     -- 20000 de schimburi de context
    INSERT INTO temp_table_pnu VALUES v_linii(i);
  END LOOP;
  v_t_for := DBMS_UTILITY.GET_TIME - v_start;
  v_start := DBMS_UTILITY.GET_TIME;
  FORALL i IN 1..c_n                       -- un singur schimb de context
    INSERT INTO temp_table_pnu VALUES v_linii(i);
  v_t_forall := DBMS_UTILITY.GET_TIME - v_start;
  -- la tine afișează și v_t_for, v_t_forall: valorile depind de calculator
  DBMS_OUTPUT.PUT_LINE('FORALL mai rapid: ' || CASE WHEN v_t_forall < v_t_for THEN 'da' ELSE 'nu' END);
END;
/
SELECT COUNT(*) AS linii FROM temp_table_pnu;
-- #endregion
