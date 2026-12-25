-- #region solutie
DECLARE
  CURSOR emp_cursor IS
    SELECT last_name, salary, manager_id
    FROM   employees
    WHERE  department_id = &p_dep
    ORDER  BY last_name, employee_id;
  v_nr PLS_INTEGER := 0;
BEGIN
  FOR r IN emp_cursor LOOP
    IF r.salary < 5000 AND r.manager_id IN (101, 124) THEN
      v_nr := v_nr + 1;
      DBMS_OUTPUT.PUT_LINE(r.last_name || ' va fi propus pentru marire');
    ELSE
      DBMS_OUTPUT.PUT_LINE(r.last_name || ' nu va fi propus pentru marire');
    END IF;
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('Propusi: ' || v_nr);
END;
/
-- #endregion
