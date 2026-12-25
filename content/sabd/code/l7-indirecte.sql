-- Lab 7, 4.4: dependente directe si indirecte
-- #region solutie
COLUMN name            FORMAT A16
COLUMN obiect          FORMAT A24
COLUMN object_name     FORMAT A20
COLUMN referenced_name FORMAT A30
SELECT referenced_name, referenced_type
FROM   user_dependencies WHERE name = 'ADD_EMP_PNU'
ORDER  BY referenced_type, referenced_name;

-- un al treilea nivel, ca dependenta indirecta sa fie vizibila
CREATE OR REPLACE PROCEDURE nivel3_pnu IS
BEGIN
  DBMS_OUTPUT.PUT_LINE(dependent_pnu(1));
END nivel3_pnu;
/
SELECT LEVEL AS nivel, LPAD(' ', 2 * (LEVEL - 1)) || name AS obiect, type
FROM   user_dependencies
START  WITH referenced_name = 'HELPER_PNU'
CONNECT BY referenced_name = PRIOR name;

-- invalidam lantul, apoi recompilam doar obiectele invalide
CREATE OR REPLACE FUNCTION helper_pnu (p_x NUMBER, p_y NUMBER, p_z NUMBER DEFAULT 0) RETURN NUMBER IS
BEGIN
  RETURN p_x * p_y + p_z;
END helper_pnu;
/
SELECT object_name, status FROM user_objects WHERE object_name IN ('DEPENDENT_PNU', 'NIVEL3_PNU') ORDER BY object_name;
EXECUTE DBMS_UTILITY.COMPILE_SCHEMA(schema => USER, compile_all => FALSE)
SELECT object_name, status FROM user_objects WHERE object_name IN ('DEPENDENT_PNU', 'NIVEL3_PNU') ORDER BY object_name;
-- #endregion
SELECT COUNT(*) AS invalide FROM user_objects WHERE status = 'INVALID';
