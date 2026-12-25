-- Lab 6, 5.1: cautare cu filtre optionale
-- #region solutie
DECLARE
  v_job employees.job_id%TYPE        := '&p_job';             -- gol inseamna NULL
  v_dep employees.department_id%TYPE := TO_NUMBER('&p_dep');
  v_sal employees.salary%TYPE        := TO_NUMBER('&p_sal');
  TYPE t_emp IS TABLE OF employees%ROWTYPE;
  v_emp t_emp;
  v_c   SYS_REFCURSOR;
BEGIN
  OPEN v_c FOR
    'SELECT * FROM employees
     WHERE (:1 IS NULL OR job_id = :1)
       AND (:2 IS NULL OR department_id = :2)
       AND (:3 IS NULL OR salary >= :3)
     ORDER BY employee_id'
    USING v_job, v_job, v_dep, v_dep, v_sal, v_sal;           -- cate o valoare pentru fiecare aparitie
  FETCH v_c BULK COLLECT INTO v_emp;
  CLOSE v_c;
  DBMS_OUTPUT.PUT_LINE('Gasiti: ' || v_emp.COUNT);
  FOR i IN 1..LEAST(5, v_emp.COUNT) LOOP
    DBMS_OUTPUT.PUT_LINE('  ' || v_emp(i).last_name || ', ' || v_emp(i).job_id || ', ' || v_emp(i).salary);
  END LOOP;
END;
/
-- #endregion
