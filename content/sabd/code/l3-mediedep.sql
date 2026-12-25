-- #region solutie
DECLARE
  TYPE t_stat IS RECORD (suma NUMBER := 0, nr PLS_INTEGER := 0);
  TYPE t_tab  IS TABLE OF t_stat INDEX BY PLS_INTEGER;
  v_tab t_tab;
  v_k   PLS_INTEGER;
BEGIN
  FOR r IN (SELECT department_id, salary FROM employees
            WHERE  department_id IS NOT NULL) LOOP
    IF v_tab.EXISTS(r.department_id) THEN
      v_tab(r.department_id).suma := v_tab(r.department_id).suma + r.salary;
      v_tab(r.department_id).nr   := v_tab(r.department_id).nr + 1;
    ELSE
      v_tab(r.department_id).suma := r.salary;
      v_tab(r.department_id).nr   := 1;
    END IF;
  END LOOP;
  v_k := v_tab.FIRST;
  WHILE v_k IS NOT NULL LOOP
    DBMS_OUTPUT.PUT_LINE(v_k || ' ' || ROUND(v_tab(v_k).suma / v_tab(v_k).nr, 2));
    v_k := v_tab.NEXT(v_k);
  END LOOP;
END;
/
SELECT department_id, ROUND(AVG(salary), 2) AS media
FROM   employees GROUP BY department_id ORDER BY department_id;
-- #endregion
