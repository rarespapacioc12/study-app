-- #region solutie
-- varianta greșită: COMMIT în ciclul unui cursor FOR UPDATE
DECLARE
  CURSOR c IS
    SELECT employee_id FROM emp_pnu WHERE department_id = 60 ORDER BY employee_id FOR UPDATE OF salary;
  v_cod emp_pnu.employee_id%TYPE;
  v_nr  PLS_INTEGER := 0;
BEGIN
  OPEN c;
  LOOP
    FETCH c INTO v_cod;
    EXIT WHEN c%NOTFOUND;
    UPDATE emp_pnu SET salary = salary + 100 WHERE CURRENT OF c;
    v_nr := v_nr + 1;
    COMMIT;                                  -- eliberează blocările
  END LOOP;
  CLOSE c;
EXCEPTION
  WHEN OTHERS THEN
    DBMS_OUTPUT.PUT_LINE('Dupa ' || v_nr || ' linie: ' || SQLERRM);
    IF c%ISOPEN THEN CLOSE c; END IF;
END;
/
-- varianta cu ROWID, fără FOR UPDATE
DECLARE
  CURSOR c IS
    SELECT ROWID AS rid, employee_id FROM emp_pnu WHERE department_id = 60 ORDER BY employee_id;
  v_nr PLS_INTEGER := 0;
BEGIN
  FOR r IN c LOOP
    UPDATE emp_pnu SET salary = salary + 100 WHERE ROWID = r.rid;
    v_nr := v_nr + SQL%ROWCOUNT;
    COMMIT;
  END LOOP;
  DBMS_OUTPUT.PUT_LINE('Cu ROWID: ' || v_nr || ' linii');
END;
/
-- #endregion
