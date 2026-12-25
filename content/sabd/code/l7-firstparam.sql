-- Lab 7, 2.2: DROP si recreare cu parametru
-- #region solutie
DROP PROCEDURE first_pnu;
CREATE PROCEDURE first_pnu (p_nume IN VARCHAR2) IS
BEGIN
  DBMS_OUTPUT.PUT_LINE(p_nume || ' invata PL/SQL');
END first_pnu;
/
EXECUTE first_pnu(USER)
-- #endregion
