-- #region solutie
DECLARE
  v_dep   emp_pnu.department_id%TYPE := &p_dep;
  v_media NUMBER;
BEGIN
  SELECT AVG(salary) INTO v_media FROM emp_pnu WHERE department_id = v_dep;
  DELETE FROM bonus_pnu
  WHERE  cod_ang IN (SELECT employee_id FROM emp_pnu WHERE department_id = v_dep);
  INSERT INTO bonus_pnu (cod_ang, valoare)
  SELECT employee_id, salary * CASE WHEN salary >= v_media THEN 0.10 ELSE 0.05 END
  FROM   emp_pnu
  WHERE  department_id = v_dep;
  DBMS_OUTPUT.PUT_LINE('Departamentul ' || v_dep || ': ' || SQL%ROWCOUNT || ' bonusuri acordate');
END;
/
-- #endregion
