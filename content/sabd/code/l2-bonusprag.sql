-- #region solutie
DECLARE
  c_rata_mare CONSTANT NUMBER(3,2) := 0.10;
  c_rata_mica CONSTANT NUMBER(3,2) := 0.05;
  v_dep       emp_pnu.department_id%TYPE := &p_dep;
  v_prag      NUMBER;
BEGIN
  -- pragul: &p_procent % din media departamentului
  SELECT AVG(salary) * &p_procent / 100
  INTO   v_prag
  FROM   emp_pnu
  WHERE  department_id = v_dep;
  DELETE FROM bonus_pnu
  WHERE  cod_ang IN (SELECT employee_id FROM emp_pnu WHERE department_id = v_dep);
  INSERT INTO bonus_pnu (cod_ang, valoare)
  SELECT employee_id, salary * CASE WHEN salary >= v_prag THEN c_rata_mare ELSE c_rata_mica END
  FROM   emp_pnu
  WHERE  department_id = v_dep;
  DBMS_OUTPUT.PUT_LINE(SQL%ROWCOUNT || ' bonusuri, prag ' || ROUND(v_prag, 2));
END;
/
-- #endregion
