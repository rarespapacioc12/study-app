-- Lab 6, 5.4 (*): rezultatele cautarii intr-un tabel creat dinamic
-- #region solutie
DECLARE
  v_job employees.job_id%TYPE        := '&p_job';
  v_dep employees.department_id%TYPE := TO_NUMBER('&p_dep');
  v_sal employees.salary%TYPE        := TO_NUMBER('&p_sal');
  v_sql VARCHAR2(1000) := 'CREATE TABLE rezultate_dyn_pnu AS
    SELECT employee_id, last_name, job_id, salary, department_id FROM employees WHERE 1 = 1';
  v_nr  PLS_INTEGER;
  e_tabel_inexistent EXCEPTION;
  PRAGMA EXCEPTION_INIT(e_tabel_inexistent, -942);
BEGIN
  BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE rezultate_dyn_pnu PURGE';
  EXCEPTION
    WHEN e_tabel_inexistent THEN NULL;                        -- prima rulare
  END;
  -- LDD nu accepta variabile de legatura (ORA-01027): textul se transforma in literal sigur
  IF v_job IS NOT NULL THEN
    v_sql := v_sql || ' AND job_id = ' || DBMS_ASSERT.ENQUOTE_LITERAL(REPLACE(v_job, '''', ''''''));
  END IF;
  IF v_dep IS NOT NULL THEN
    v_sql := v_sql || ' AND department_id = ' || TO_CHAR(v_dep);   -- numar, deja convertit
  END IF;
  IF v_sal IS NOT NULL THEN
    v_sql := v_sql || ' AND salary >= ' || TO_CHAR(v_sal, 'TM9', 'NLS_NUMERIC_CHARACTERS=''.,''');
  END IF;
  EXECUTE IMMEDIATE v_sql;
  EXECUTE IMMEDIATE 'SELECT COUNT(*) FROM rezultate_dyn_pnu' INTO v_nr;
  DBMS_OUTPUT.PUT_LINE('Linii scrise in rezultate_dyn_pnu: ' || v_nr);
END;
/
-- #endregion
