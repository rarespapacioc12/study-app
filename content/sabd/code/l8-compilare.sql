-- #region solutie
-- Lipsește ; după SELECT
CREATE OR REPLACE PROCEDURE gresita_pnu IS
  v_nume emp_pnu.last_name%TYPE;
BEGIN
  SELECT last_name INTO v_nume
  FROM   emp_pnu
  WHERE  employee_id = 100
  DBMS_OUTPUT.PUT_LINE(v_nume);
END;
/
SHOW ERRORS
SELECT line, position, text
FROM   user_errors
WHERE  UPPER(name) = 'GRESITA_PNU'
ORDER BY sequence;
DROP PROCEDURE gresita_pnu;
-- #endregion
