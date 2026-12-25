-- Lab 6, 5.2: cautare cu filtre optionale si ordine aleasa dintr-o lista alba
-- #region solutie
DECLARE
  v_job employees.job_id%TYPE        := '&p_job';
  v_dep employees.department_id%TYPE := TO_NUMBER('&p_dep');
  v_sal employees.salary%TYPE        := TO_NUMBER('&p_sal');
  v_ord VARCHAR2(200)                := UPPER(TRIM('&p_ord'));
  TYPE t_emp IS TABLE OF employees%ROWTYPE;
  v_emp t_emp;
  v_c   SYS_REFCURSOR;
BEGIN
  v_ord := NVL(v_ord, 'LAST_NAME');                           -- ordinea implicita
  IF v_ord NOT IN ('LAST_NAME', 'SALARY', 'HIRE_DATE') THEN
    RAISE_APPLICATION_ERROR(-20001, 'Coloana de sortare nepermisa: ' || v_ord);
  END IF;
  OPEN v_c FOR
    'SELECT * FROM employees
     WHERE (:1 IS NULL OR job_id = :1)
       AND (:2 IS NULL OR department_id = :2)
       AND (:3 IS NULL OR salary >= :3)
     ORDER BY ' || v_ord || ', employee_id'
    USING v_job, v_job, v_dep, v_dep, v_sal, v_sal;
  FETCH v_c BULK COLLECT INTO v_emp;
  CLOSE v_c;
  DBMS_OUTPUT.PUT_LINE('Gasiti: ' || v_emp.COUNT || ', ordonati dupa ' || v_ord);
  FOR i IN 1..LEAST(5, v_emp.COUNT) LOOP
    DBMS_OUTPUT.PUT_LINE('  ' || v_emp(i).last_name || ', ' || v_emp(i).salary || ', ' || TO_CHAR(v_emp(i).hire_date, 'DD.MM.YYYY'));
  END LOOP;
END;
/
-- #endregion
