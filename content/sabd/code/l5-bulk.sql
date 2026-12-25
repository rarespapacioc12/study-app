-- #region solutie
DECLARE
  CURSOR c IS
    SELECT employee_id FROM emp_pnu
    WHERE  hire_date < DATE '1995-01-01' AND commission_pct IS NULL
    FOR UPDATE OF salary;
  TYPE t_coduri IS TABLE OF emp_pnu.employee_id%TYPE;
  v_coduri t_coduri;
  v_nr     PLS_INTEGER := 0;
  PROCEDURE p_raport(p_metoda VARCHAR2) IS
    v_total NUMBER;
  BEGIN
    SELECT SUM(salary) INTO v_total FROM emp_pnu;
    DBMS_OUTPUT.PUT_LINE(p_metoda || ': ' || v_nr || ' linii, total ' || v_total);
  END;
BEGIN
  -- 1. cursor FOR UPDATE și WHERE CURRENT OF
  FOR r IN c LOOP
    UPDATE emp_pnu SET salary = salary * 2 WHERE CURRENT OF c;
    v_nr := v_nr + SQL%ROWCOUNT;
  END LOOP;
  p_raport('Cursor');
  ROLLBACK;
  -- 2. BULK COLLECT și FORALL
  OPEN c;
  FETCH c BULK COLLECT INTO v_coduri;
  CLOSE c;
  FORALL i IN 1..v_coduri.COUNT
    UPDATE emp_pnu SET salary = salary * 2 WHERE employee_id = v_coduri(i);
  v_nr := SQL%ROWCOUNT;
  p_raport('FORALL');
  ROLLBACK;
  -- 3. un singur UPDATE
  UPDATE emp_pnu SET salary = salary * 2
  WHERE  hire_date < DATE '1995-01-01' AND commission_pct IS NULL;
  v_nr := SQL%ROWCOUNT;
  p_raport('UPDATE');
  ROLLBACK;
END;
/
-- #endregion
