-- #region solutie
DECLARE
  v_oras  locations.city%TYPE;
  v_media employees.salary%TYPE;
  v_data  employees.hire_date%TYPE;
  v_nume  VARCHAR2(50);
BEGIN
  -- 2.1: departament inexistent sau fara locatie
  BEGIN
    SELECT l.city INTO v_oras
    FROM   departments d JOIN locations l ON d.location_id = l.location_id
    WHERE  d.department_id = 999;
  EXCEPTION
    WHEN NO_DATA_FOUND THEN DBMS_OUTPUT.PUT_LINE('2.1: NO_DATA_FOUND');
  END;
  -- 2.2: functia de grup fara GROUP BY da mereu o linie
  SELECT AVG(salary) INTO v_media FROM employees WHERE department_id = 999;
  DBMS_OUTPUT.PUT_LINE('2.2: nicio exceptie, media este [' || v_media || ']');
  -- 2.5: conditie mereu adevarata
  BEGIN
    SELECT hire_date INTO v_data FROM employees WHERE employee_id = employee_id;
  EXCEPTION
    WHEN TOO_MANY_ROWS THEN DBMS_OUTPUT.PUT_LINE('2.5: TOO_MANY_ROWS');
  END;
  -- 2.6: cod inexistent
  BEGIN
    SELECT first_name || ' ' || last_name INTO v_nume FROM employees WHERE employee_id = 999;
  EXCEPTION
    WHEN NO_DATA_FOUND THEN DBMS_OUTPUT.PUT_LINE('2.6: NO_DATA_FOUND');
  END;
END;
/
-- #endregion
