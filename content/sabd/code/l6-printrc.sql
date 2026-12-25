-- Lab 6, 4.1: cursor transmis clientului
-- #region solutie
VARIABLE rc REFCURSOR
BEGIN
  OPEN :rc FOR SELECT department_id, department_name FROM departments ORDER BY department_id;
END;
/
PRINT rc
-- #endregion
