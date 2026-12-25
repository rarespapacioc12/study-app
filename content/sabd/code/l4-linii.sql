-- #region solutie
DECLARE
  TYPE t_linii  IS TABLE OF employees%ROWTYPE;
  TYPE t_grupuri IS TABLE OF t_linii INDEX BY PLS_INTEGER;
  v t_grupuri;
BEGIN
  v(1) := t_linii();                 -- tabloul imbricat interior cere constructor
  v(1).EXTEND;
  SELECT * INTO v(1)(1) FROM employees WHERE employee_id = 200;
  v(2) := t_linii();
  v(2).EXTEND;
  v(2)(1).last_name  := 'Popescu';   -- restul câmpurilor rămân NULL
  v(2)(1).first_name := 'Ana';
  FOR i IN 1..v.COUNT LOOP
    FOR j IN 1..v(i).COUNT LOOP
      DBMS_OUTPUT.PUT_LINE('v(' || i || ')(' || j || '): cod ' ||
        NVL(TO_CHAR(v(i)(j).employee_id), 'NULL') || ', ' || v(i)(j).last_name || ' ' ||
        v(i)(j).first_name || ', job ' || NVL(v(i)(j).job_id, 'NULL'));
    END LOOP;
  END LOOP;
END;
/
-- #endregion
