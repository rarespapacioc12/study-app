-- #region solutie
SET SERVEROUTPUT ON
VARIABLE g_medie NUMBER
BEGIN
  SELECT ROUND(AVG(salary)) INTO :g_medie
  FROM   employees
  WHERE  department_id = &p_dep;   -- textul lui &p_dep este înlocuit înainte de trimiterea la server
END;
/
PRINT g_medie
-- variabila de legătură se poate folosi și în SQL
SELECT COUNT(*) AS peste_medie
FROM   employees
WHERE  department_id = &p_dep AND salary > :g_medie;
-- #endregion
