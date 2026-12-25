-- Lab 6, 5.3: sirul contine doar filtrele active
-- #region solutie
DECLARE
  v_job employees.job_id%TYPE        := '&p_job';
  v_dep employees.department_id%TYPE := TO_NUMBER('&p_dep');
  v_sal employees.salary%TYPE        := TO_NUMBER('&p_sal');
  v_sql VARCHAR2(500) := 'SELECT * FROM employees WHERE 1 = 1';
  TYPE t_emp IS TABLE OF employees%ROWTYPE;
  v_emp t_emp;
  v_c   SYS_REFCURSOR;
BEGIN
  -- ramura ELSE pastreaza variabila de legatura, dar conditia este mereu adevarata
  v_sql := v_sql || CASE WHEN v_job IS NOT NULL THEN ' AND job_id = :job'        ELSE ' AND (1 = 1 OR :job IS NULL)' END;
  v_sql := v_sql || CASE WHEN v_dep IS NOT NULL THEN ' AND department_id = :dep' ELSE ' AND (1 = 1 OR :dep IS NULL)' END;
  v_sql := v_sql || CASE WHEN v_sal IS NOT NULL THEN ' AND salary >= :sal'       ELSE ' AND (1 = 1 OR :sal IS NULL)' END;
  DBMS_OUTPUT.PUT_LINE(v_sql);
  OPEN v_c FOR v_sql USING v_job, v_dep, v_sal;               -- mereu trei valori
  FETCH v_c BULK COLLECT INTO v_emp;
  CLOSE v_c;
  DBMS_OUTPUT.PUT_LINE('Gasiti: ' || v_emp.COUNT);
END;
/
-- #endregion
