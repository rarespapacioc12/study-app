-- #region solutie
VARIABLE g_nume VARCHAR2(50)
BEGIN
  SELECT first_name || ' ' || last_name
  INTO   :g_nume
  FROM   employees
  WHERE  employee_id = &p_cod;
END;
/
PRINT g_nume
-- #endregion
