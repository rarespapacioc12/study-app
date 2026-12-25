-- #region solutie
CREATE OR REPLACE PACKAGE erori_pkg_pnu AS     -- nu are nevoie de corp
  c_dep_invalid CONSTANT PLS_INTEGER := -20323;
  e_dep_invalid EXCEPTION;
  PRAGMA EXCEPTION_INIT(e_dep_invalid, -20323);
END erori_pkg_pnu;
/
CREATE OR REPLACE PROCEDURE test_err_pnu (p_dep IN dep_pnu.department_id%TYPE) IS
BEGIN
  IF NOT emp_pkg_pnu.valid_deptid(p_dep) THEN
    RAISE_APPLICATION_ERROR(erori_pkg_pnu.c_dep_invalid, 'departament invalid: ' || p_dep);
  END IF;
  DBMS_OUTPUT.PUT_LINE('departament valid: ' || p_dep);
END;
/
BEGIN
  test_err_pnu(80);
  test_err_pnu(15);
EXCEPTION
  WHEN erori_pkg_pnu.e_dep_invalid THEN
    DBMS_OUTPUT.PUT_LINE('tratat: ' || SQLERRM);
END;
/
-- #endregion
