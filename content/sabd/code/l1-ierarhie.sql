COLUMN angajat FORMAT A40
-- #region solutie
SELECT LEVEL AS nivel,
       LPAD(' ', 3 * (LEVEL - 1)) || last_name AS angajat,
       employee_id, manager_id
FROM   employees
START  WITH employee_id = 100
CONNECT BY PRIOR employee_id = manager_id     -- codul părintelui = șeful copilului
ORDER  SIBLINGS BY last_name;
-- #endregion
