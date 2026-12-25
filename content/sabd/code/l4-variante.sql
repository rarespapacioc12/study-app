-- #region solutie
DECLARE
  TYPE t_coduri IS TABLE OF emp_pnu.employee_id%TYPE;
  v_coduri t_coduri;
  v_nr     PLS_INTEGER := 0;
  PROCEDURE p_raport(p_metoda VARCHAR2, p_nr NUMBER) IS
    v_total NUMBER;
  BEGIN
    SELECT SUM(salary) INTO v_total FROM emp_pnu WHERE department_id = 50;
    DBMS_OUTPUT.PUT_LINE(RPAD(p_metoda, 8) || p_nr || ' linii, total ' || v_total);
  END;
BEGIN
  -- 1. buclă: câte o comandă UPDATE pentru fiecare angajat
  FOR r IN (SELECT employee_id FROM emp_pnu WHERE department_id = 50 AND salary < 5000) LOOP
    UPDATE emp_pnu SET salary = salary * 1.1 WHERE employee_id = r.employee_id;
    v_nr := v_nr + SQL%ROWCOUNT;
  END LOOP;
  p_raport('Bucla', v_nr);
  ROLLBACK;
  -- 2. BULK COLLECT și FORALL: două schimburi de context
  SELECT employee_id BULK COLLECT INTO v_coduri
  FROM   emp_pnu WHERE department_id = 50 AND salary < 5000;
  FORALL i IN 1..v_coduri.COUNT
    UPDATE emp_pnu SET salary = salary * 1.1 WHERE employee_id = v_coduri(i);
  v_nr := SQL%ROWCOUNT;
  p_raport('FORALL', v_nr);
  ROLLBACK;
  -- 3. SQL pur: o singură comandă
  UPDATE emp_pnu SET salary = salary * 1.1 WHERE department_id = 50 AND salary < 5000;
  v_nr := SQL%ROWCOUNT;
  p_raport('UPDATE', v_nr);
  ROLLBACK;
END;
/
-- #endregion
