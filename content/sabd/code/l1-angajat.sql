-- #region solutie
DECLARE
  v_nume    employees.last_name%TYPE;
  v_salariu employees.salary%TYPE;
BEGIN
  SELECT last_name, salary
  INTO   v_nume, v_salariu
  FROM   employees
  WHERE  employee_id = &p_cod;
  DBMS_OUTPUT.PUT_LINE(v_nume || ' are salariul ' || v_salariu);
END;
/
-- #endregion
