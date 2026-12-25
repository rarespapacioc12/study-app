-- #region solutie
DECLARE
  CURSOR c IS
    SELECT d.department_id, d.department_name, e.last_name, e.salary
    FROM   employees e JOIN departments d ON d.department_id = e.department_id
    ORDER  BY d.department_id, e.last_name, e.employee_id;
  v_dep   departments.department_id%TYPE;      -- departamentul grupului curent
  v_nr    PLS_INTEGER := 0;
  v_sub   NUMBER := 0;
  v_total NUMBER := 0;
  PROCEDURE p_subtotal IS
  BEGIN
    DBMS_OUTPUT.PUT_LINE('  Subtotal ' || v_dep || ': ' || v_sub || ', angajati: ' || v_nr);
  END;
BEGIN
  FOR r IN c LOOP
    IF v_dep IS NULL OR v_dep <> r.department_id THEN     -- ruptura de control
      IF v_dep IS NOT NULL THEN
        p_subtotal;
      END IF;
      DBMS_OUTPUT.PUT_LINE('Departamentul ' || r.department_id || ' ' || r.department_name);
      v_dep := r.department_id;
      v_nr  := 0;
      v_sub := 0;
    END IF;
    DBMS_OUTPUT.PUT_LINE('  ' || RPAD(r.last_name, 14) || LPAD(r.salary, 6));
    v_nr    := v_nr + 1;
    v_sub   := v_sub + r.salary;
    v_total := v_total + r.salary;
  END LOOP;
  IF v_dep IS NOT NULL THEN
    p_subtotal;                                           -- ultimul grup
  END IF;
  DBMS_OUTPUT.PUT_LINE('Total general: ' || v_total);
END;
/
-- verificare
SELECT department_id, SUM(salary) AS total, COUNT(*) AS nr
FROM   employees
WHERE  department_id IS NOT NULL
GROUP  BY ROLLUP(department_id)
ORDER  BY department_id;
-- #endregion
