-- Lab 7, tema 4: salariul devine media angajatilor cu comision dintr-un departament
-- #region solutie
CREATE OR REPLACE PROCEDURE sal_la_medie_pnu (p_cod IN emp_pnu.employee_id%TYPE,
                                              p_dep IN emp_pnu.department_id%TYPE) IS
  v_medie NUMBER;
BEGIN
  SELECT AVG(salary) INTO v_medie FROM emp_pnu
  WHERE  department_id = p_dep AND commission_pct IS NOT NULL;
  IF v_medie IS NULL THEN                              -- AVG pe zero linii da NULL, nu NO_DATA_FOUND
    RAISE_APPLICATION_ERROR(-20501, 'Departamentul ' || p_dep || ' nu are angajati cu comision');
  END IF;
  UPDATE emp_pnu SET salary = ROUND(v_medie, 2) WHERE employee_id = p_cod;
  IF SQL%NOTFOUND THEN
    RAISE_APPLICATION_ERROR(-20502, 'Angajatul ' || p_cod || ' nu exista');
  END IF;
END sal_la_medie_pnu;
/
EXECUTE sal_la_medie_pnu(100, 80)
SELECT salary FROM emp_pnu WHERE employee_id = 100;
ROLLBACK;
-- #endregion
SELECT ROUND(AVG(salary), 2) AS media FROM employees WHERE department_id = 80 AND commission_pct IS NOT NULL;
BEGIN
  sal_la_medie_pnu(100, 50);
EXCEPTION
  WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE(SQLERRM);
END;
/
BEGIN
  sal_la_medie_pnu(999, 80);
EXCEPTION
  WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE(SQLERRM);
END;
/
