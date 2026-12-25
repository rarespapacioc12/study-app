-- #region solutie
DECLARE
  e_nu_unul EXCEPTION;
  v_nr   NUMBER;
  v_nume emp_pnu.last_name%TYPE;
  v_data emp_pnu.hire_date%TYPE;
BEGIN
  -- numărăm întâi: COUNT(*) întoarce mereu exact o linie, deci nu ridică erori
  SELECT COUNT(*) INTO v_nr
  FROM   emp_pnu
  WHERE  department_id = &p_cod
  AND    hire_date = (SELECT MAX(hire_date) FROM emp_pnu WHERE department_id = &p_cod);
  IF v_nr <> 1 THEN
    RAISE e_nu_unul;
  END IF;
  SELECT last_name, hire_date INTO v_nume, v_data
  FROM   emp_pnu
  WHERE  department_id = &p_cod
  AND    hire_date = (SELECT MAX(hire_date) FROM emp_pnu WHERE department_id = &p_cod);
  DBMS_OUTPUT.PUT_LINE('Cel mai recent: ' || v_nume || ', ' || TO_CHAR(v_data, 'DD-MM-YYYY'));
EXCEPTION
  WHEN e_nu_unul THEN
    INSERT INTO erori_pnu
    VALUES (-20200, 'Departamentul ' || &p_cod || ': ' || v_nr || ' angajati cu data maxima');
    DBMS_OUTPUT.PUT_LINE('Eroare memorata: -20200');
END;
/
-- #endregion
