-- #region solutie
-- Sesiunea A, fără COMMIT:  UPDATE emp_pnu SET salary = salary WHERE department_id = 50;
-- Sesiunea B rulează blocul acesta:
DECLARE
  CURSOR c_nowait IS
    SELECT employee_id FROM emp_pnu WHERE department_id = 50 FOR UPDATE NOWAIT;
  CURSOR c_wait IS
    SELECT employee_id FROM emp_pnu WHERE department_id = 50 FOR UPDATE WAIT 5;
  CURSOR c_skip IS
    SELECT employee_id FROM emp_pnu WHERE department_id = 50 FOR UPDATE SKIP LOCKED;
  v_cod emp_pnu.employee_id%TYPE;
  v_nr  PLS_INTEGER := 0;
  v_start NUMBER;
BEGIN
  BEGIN
    OPEN c_nowait;                               -- blocarea se cere la OPEN
    DBMS_OUTPUT.PUT_LINE('NOWAIT: liniile sunt libere');
    CLOSE c_nowait;
  EXCEPTION
    WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('NOWAIT: ORA' || SQLCODE);
  END;
  v_start := DBMS_UTILITY.GET_TIME;              -- sutimi de secundă
  BEGIN
    OPEN c_wait;                                 -- așteaptă cel mult 5 secunde
    DBMS_OUTPUT.PUT_LINE('WAIT 5: liniile sunt libere');
    CLOSE c_wait;
  EXCEPTION
    WHEN OTHERS THEN
      DBMS_OUTPUT.PUT_LINE('WAIT 5: ORA' || SQLCODE || ', a asteptat 5 secunde: ' ||
        CASE WHEN DBMS_UTILITY.GET_TIME - v_start >= 490 THEN 'da' ELSE 'nu' END);
  END;
  OPEN c_skip;                                   -- nu dă eroare
  LOOP
    FETCH c_skip INTO v_cod;
    EXIT WHEN c_skip%NOTFOUND;
    v_nr := v_nr + 1;
  END LOOP;
  CLOSE c_skip;
  DBMS_OUTPUT.PUT_LINE('SKIP LOCKED: ' || v_nr || ' linii');
  ROLLBACK;
END;
/
-- #endregion
