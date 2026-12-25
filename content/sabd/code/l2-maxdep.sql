-- #region solutie
VARIABLE g_max_dep NUMBER
BEGIN
  SELECT MAX(department_id) INTO :g_max_dep FROM dep_pnu;
END;
/
PRINT g_max_dep
-- #endregion
