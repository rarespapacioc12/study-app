-- #region solutie
DECLARE
  CURSOR c_dep IS
    SELECT department_id, department_name FROM departments ORDER BY department_id;
  CURSOR c_ang (p_dep departments.department_id%TYPE) IS
    SELECT last_name, salary, hire_date
    FROM   employees
    WHERE  department_id = p_dep
    ORDER  BY salary DESC, employee_id;
  v_platit c_ang%ROWTYPE;
  v_recent c_ang%ROWTYPE;
BEGIN
  FOR d IN c_dep LOOP
    v_platit := NULL;                          -- altfel rămân valorile departamentului anterior
    v_recent := NULL;
    FOR a IN c_ang(d.department_id) LOOP
      IF v_platit.last_name IS NULL THEN       -- prima linie are salariul maxim
        v_platit := a;
      END IF;
      IF v_recent.hire_date IS NULL OR a.hire_date > v_recent.hire_date THEN
        v_recent := a;
      END IF;
    END LOOP;
    IF v_platit.last_name IS NOT NULL THEN
      DBMS_OUTPUT.PUT_LINE(d.department_name || ': cel mai bine platit ' || v_platit.last_name || ' (' || v_platit.salary ||
        '), cel mai recent ' || v_recent.last_name || ' (' || TO_CHAR(v_recent.hire_date, 'DD-MM-YYYY') || ')');
    END IF;
  END LOOP;
END;
/
-- verificare cu funcții analitice
SELECT DISTINCT department_id,
       FIRST_VALUE(last_name) OVER (PARTITION BY department_id ORDER BY salary DESC, employee_id) AS platit,
       FIRST_VALUE(last_name) OVER (PARTITION BY department_id ORDER BY hire_date DESC, salary DESC, employee_id) AS recent
FROM   employees
WHERE  department_id IS NOT NULL
ORDER  BY department_id;
-- #endregion
