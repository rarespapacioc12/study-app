-- #region solutie
CREATE OR REPLACE PROCEDURE muta_angajat_pnu (
  p_emp     IN emp_pnu.employee_id%TYPE,
  p_dep_nou IN emp_pnu.department_id%TYPE
) IS
  c_max CONSTANT PLS_INTEGER := 50;
  v_dep emp_pnu.department_id%TYPE;
  v_nr  NUMBER;
BEGIN
  BEGIN
    SELECT department_id INTO v_dep FROM emp_pnu WHERE employee_id = p_emp;
  EXCEPTION
    WHEN NO_DATA_FOUND THEN
      RAISE_APPLICATION_ERROR(-20401, 'angajatul ' || p_emp || ' nu exista');
  END;
  SELECT COUNT(*) INTO v_nr FROM dep_pnu WHERE department_id = p_dep_nou;
  IF v_nr = 0 THEN
    RAISE_APPLICATION_ERROR(-20402, 'departamentul ' || p_dep_nou || ' nu exista');
  END IF;
  IF v_dep = p_dep_nou THEN
    RAISE_APPLICATION_ERROR(-20403, 'angajatul ' || p_emp || ' lucreaza deja in ' || p_dep_nou);
  END IF;
  SELECT COUNT(*) INTO v_nr FROM dep_pnu WHERE manager_id = p_emp;
  IF v_nr > 0 THEN
    RAISE_APPLICATION_ERROR(-20404, 'angajatul ' || p_emp || ' este manager de departament');
  END IF;
  -- verificarea nouă
  SELECT COUNT(*) INTO v_nr FROM emp_pnu WHERE department_id = p_dep_nou;
  IF v_nr >= c_max THEN
    RAISE_APPLICATION_ERROR(-20405, 'departamentul ' || p_dep_nou || ' are deja ' || v_nr || ' angajati');
  END IF;
  UPDATE emp_pnu SET department_id = p_dep_nou WHERE employee_id = p_emp;
EXCEPTION
  WHEN OTHERS THEN
    log_eroare_pnu('MUTA_ANGAJAT_PNU', SQLCODE, SQLERRM, DBMS_UTILITY.FORMAT_ERROR_BACKTRACE);
    RAISE;
END;
/
-- #endregion
