-- #region solutie
DECLARE
  v_salariu employees.salary%TYPE;
  v_bonus   NUMBER(8,2);
BEGIN
  SELECT salary INTO v_salariu FROM employees WHERE employee_id = &p_cod;
  v_bonus := v_salariu * CASE
                           WHEN v_salariu < 3000 THEN 0.20
                           WHEN v_salariu < 7000 THEN 0.10
                           ELSE 0.05
                         END;
  DBMS_OUTPUT.PUT_LINE('Salariu ' || v_salariu || ', bonus ' || v_bonus);
END;
/
-- aceeasi regula in SQL pur
SELECT salary, salary * CASE WHEN salary < 3000 THEN 0.20
                             WHEN salary < 7000 THEN 0.10
                             ELSE 0.05 END AS bonus
FROM   employees
WHERE  employee_id = &p_cod;
-- #endregion
