-- #region solutie
DECLARE
  e_parinte_lipsa EXCEPTION;
  PRAGMA EXCEPTION_INIT(e_parinte_lipsa, -2291);
  e_null EXCEPTION;
  PRAGMA EXCEPTION_INIT(e_null, -1400);
  e_check EXCEPTION;
  PRAGMA EXCEPTION_INIT(e_check, -2290);
BEGIN
  BEGIN  -- (a) departament inexistent
    INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id, department_id)
    VALUES (901, 'A', 'A901', SYSDATE, 'IT_PROG', 999);
  EXCEPTION
    WHEN e_parinte_lipsa THEN DBMS_OUTPUT.PUT_LINE('(a) ' || SQLERRM);
  END;
  BEGIN  -- (b) nume nul
    INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id)
    VALUES (902, NULL, 'B902', SYSDATE, 'IT_PROG');
  EXCEPTION
    WHEN e_null THEN DBMS_OUTPUT.PUT_LINE('(b) ' || SQLERRM);
  END;
  BEGIN  -- (c) salariu negativ
    INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id, salary)
    VALUES (903, 'C', 'C903', SYSDATE, 'IT_PROG', -5);
  EXCEPTION
    WHEN e_check THEN DBMS_OUTPUT.PUT_LINE('(c) ' || SQLERRM);
  END;
  BEGIN  -- (d) cod de angajat existent
    INSERT INTO emp_pnu (employee_id, last_name, email, hire_date, job_id)
    VALUES (100, 'D', 'D100', SYSDATE, 'IT_PROG');
  EXCEPTION
    WHEN DUP_VAL_ON_INDEX THEN DBMS_OUTPUT.PUT_LINE('(d) ' || SQLERRM);
  END;
END;
/
-- Aceeași conversie, două excepții
DECLARE
  v NUMBER;
BEGIN
  BEGIN
    v := TO_NUMBER('abc');                        -- motorul PL/SQL
  EXCEPTION
    WHEN VALUE_ERROR THEN DBMS_OUTPUT.PUT_LINE('PL/SQL: VALUE_ERROR ' || SQLCODE);
  END;
  BEGIN
    SELECT TO_NUMBER('abc') INTO v FROM dual;     -- motorul SQL
  EXCEPTION
    WHEN INVALID_NUMBER THEN DBMS_OUTPUT.PUT_LINE('SQL: INVALID_NUMBER ' || SQLCODE);
  END;
END;
/
-- #endregion
