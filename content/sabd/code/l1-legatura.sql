-- #region solutie
VARIABLE g_total NUMBER
BEGIN
  SELECT COUNT(*) INTO :g_total
  FROM   employees
  WHERE  department_id = 50;
END;
/
PRINT g_total
-- #endregion
