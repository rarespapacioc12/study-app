-- #region solutie
BEGIN
  DBMS_OUTPUT.PUT_LINE('inainte');       -- nu apare: blocul nu se compilează
  dept_pkg_pnu.nu_exista;
END;
/
DESCRIBE dept_pkg_pnu
-- #endregion
