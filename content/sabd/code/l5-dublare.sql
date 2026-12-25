-- #region solutie
DECLARE
  CURSOR c IS
    SELECT employee_id, salary
    FROM   emp_pnu
    WHERE  hire_date < DATE '1995-01-01' AND commission_pct IS NULL
    FOR UPDATE OF salary NOWAIT;
  v_nr PLS_INTEGER := 0;
BEGIN
  FOR r IN c LOOP
    UPDATE emp_pnu SET salary = salary * 2 WHERE CURRENT OF c;
    v_nr := v_nr + SQL%ROWCOUNT;
  END LOOP;
  COMMIT;                                  -- o singură dată, după ciclu
  DBMS_OUTPUT.PUT_LINE('Angajati afectati: ' || v_nr);
END;
/
SELECT employee_id, salary FROM emp_pnu WHERE employee_id IN (100, 101, 200) ORDER BY employee_id;
-- #endregion
