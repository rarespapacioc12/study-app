-- #region solutie
DECLARE
  v_rowid   ROWID;
  v_nume    emp_pnu.last_name%TYPE;
  v_prenume emp_pnu.first_name%TYPE;
  v_salariu emp_pnu.salary%TYPE;
BEGIN
  INSERT INTO emp_pnu (employee_id, first_name, last_name, email, hire_date, job_id, salary)
  VALUES (401, 'Ana', 'Popescu', 'APOPESCU', SYSDATE, 'IT_PROG', 1000)
  RETURNING ROWID INTO v_rowid;
  DBMS_OUTPUT.PUT_LINE('ROWID: ' || ROWIDTOCHAR(v_rowid));
  UPDATE emp_pnu
  SET    salary = salary * 1.3
  WHERE  ROWID = v_rowid
  RETURNING last_name, first_name, salary INTO v_nume, v_prenume, v_salariu;
  DBMS_OUTPUT.PUT_LINE('Marit: ' || v_nume || ' ' || v_prenume || ', ' || v_salariu);
  DELETE FROM emp_pnu
  WHERE  ROWID = v_rowid
  RETURNING last_name, first_name INTO v_nume, v_prenume;
  DBMS_OUTPUT.PUT_LINE('Sters: ' || v_nume || ' ' || v_prenume);
  ROLLBACK;
END;
/
-- #endregion
