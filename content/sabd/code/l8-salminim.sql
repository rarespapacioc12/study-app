-- #region solutie
-- Varianta 1: handler-ele în blocul principal
DECLARE
  v_cod emp_pnu.employee_id%TYPE;
  v_sal emp_pnu.salary%TYPE;
BEGIN
  SELECT employee_id, salary INTO v_cod, v_sal
  FROM   emp_pnu
  WHERE  department_id = &p_dep
  AND    salary = (SELECT MIN(salary) FROM emp_pnu WHERE department_id = &p_dep);
  INSERT INTO mesaje_pnu VALUES (v_cod || '-' || v_sal);
EXCEPTION
  WHEN NO_DATA_FOUND THEN
    RAISE_APPLICATION_ERROR(-20100, 'niciun angajat in departamentul ' || &p_dep);
  WHEN TOO_MANY_ROWS THEN
    RAISE_APPLICATION_ERROR(-20101, 'mai multi angajati cu salariul minim in ' || &p_dep);
END;
/
-- Varianta 2: SELECT într-un subbloc, INSERT se execută mereu
DECLARE
  v_cod emp_pnu.employee_id%TYPE;
  v_sal emp_pnu.salary%TYPE;
BEGIN
  BEGIN
    SELECT employee_id, salary INTO v_cod, v_sal
    FROM   emp_pnu
    WHERE  department_id = &p_dep
    AND    salary = (SELECT MIN(salary) FROM emp_pnu WHERE department_id = &p_dep);
  EXCEPTION
    WHEN NO_DATA_FOUND OR TOO_MANY_ROWS THEN
      v_cod := -1;
      v_sal := 0;
  END;
  INSERT INTO mesaje_pnu VALUES (v_cod || '-' || v_sal);
END;
/
-- #endregion
