-- #region solutie
DECLARE
  v_dep   emp_pnu.department_id%TYPE := &p_dep;
  v_media NUMBER;
  v_nr    PLS_INTEGER := 0;
BEGIN
  SELECT AVG(salary) INTO v_media FROM emp_pnu WHERE department_id = v_dep;
  DELETE FROM bonus_pnu
  WHERE  cod_ang IN (SELECT employee_id FROM emp_pnu WHERE department_id = v_dep);
  FOR r IN (SELECT employee_id, salary FROM emp_pnu WHERE department_id = v_dep) LOOP
    IF r.salary >= v_media THEN
      INSERT INTO bonus_pnu (cod_ang, valoare) VALUES (r.employee_id, r.salary * 0.10);
    ELSE
      INSERT INTO bonus_pnu (cod_ang, valoare) VALUES (r.employee_id, r.salary * 0.05);
    END IF;
    v_nr := v_nr + SQL%ROWCOUNT;
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('Departamentul ' || v_dep || ': ' || v_nr || ' bonusuri acordate');
END;
/
-- #endregion
