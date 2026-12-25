-- Lab 7, 1.3: procedura stocata cu trei functii locale
-- #region solutie
CREATE OR REPLACE PROCEDURE stat_dep_pnu (p_dep IN employees.department_id%TYPE) IS
  FUNCTION nr_salariati RETURN PLS_INTEGER IS
    v_nr PLS_INTEGER;
  BEGIN
    SELECT COUNT(*) INTO v_nr FROM employees WHERE department_id = p_dep;
    RETURN v_nr;
  END nr_salariati;

  FUNCTION suma_salarii RETURN NUMBER IS
    v_suma NUMBER;
  BEGIN
    SELECT NVL(SUM(salary), 0) INTO v_suma FROM employees WHERE department_id = p_dep;
    RETURN v_suma;
  END suma_salarii;

  FUNCTION nr_manageri RETURN PLS_INTEGER IS
    v_nr PLS_INTEGER;
  BEGIN
    SELECT COUNT(DISTINCT manager_id) INTO v_nr FROM employees WHERE department_id = p_dep;
    RETURN v_nr;
  END nr_manageri;
BEGIN
  DBMS_OUTPUT.PUT_LINE('Dep. ' || p_dep || ': ' || nr_salariati || ' salariati, suma ' ||
                       suma_salarii || ', manageri distincti ' || nr_manageri);
END stat_dep_pnu;
/
SHOW ERRORS
BEGIN
  stat_dep_pnu(80);
  stat_dep_pnu(50);
  stat_dep_pnu(90);
END;
/
-- #endregion
EXECUTE stat_dep_pnu(999)
SELECT department_id, COUNT(*) nr, SUM(salary) suma, COUNT(DISTINCT manager_id) manageri
FROM employees WHERE department_id IN (50, 80, 90) GROUP BY department_id ORDER BY 1;
