-- #region solutie
DECLARE
  TYPE t_dep IS TABLE OF dep_pnu%ROWTYPE INDEX BY PLS_INTEGER;
  v_dep t_dep;
BEGIN
  v_dep(1).department_id   := 300;
  v_dep(1).department_name := 'Cercetare';
  v_dep(1).manager_id      := NULL;
  v_dep(1).location_id     := NULL;
  INSERT INTO dep_pnu VALUES v_dep(1);
  DBMS_OUTPUT.PUT_LINE(SQL%ROWCOUNT || ' linie inserata');
  v_dep.DELETE;
  DBMS_OUTPUT.PUT_LINE('elemente ramase: ' || v_dep.COUNT);
END;
/
SELECT * FROM dep_pnu WHERE department_id = 300;
ROLLBACK;
-- #endregion
