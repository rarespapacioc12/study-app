-- Lab 6, tema 3: secvente repetate transformate in subprograme cu parametri
-- #region solutie
DECLARE
  v_c SYS_REFCURSOR;

  -- validarea numelui si COUNT(*) dinamic (2.3, tema 1)
  FUNCTION numar_linii(p_tabel VARCHAR2) RETURN PLS_INTEGER IS
    v_nr PLS_INTEGER;
  BEGIN
    EXECUTE IMMEDIATE 'SELECT COUNT(*) FROM ' || DBMS_ASSERT.SQL_OBJECT_NAME(p_tabel) INTO v_nr;
    RETURN v_nr;
  END;

  -- verificarea listei albe pentru ORDER BY (2.5, 5.2)
  FUNCTION coloana_valida(p_col VARCHAR2) RETURN VARCHAR2 IS
  BEGIN
    IF UPPER(p_col) IN ('LAST_NAME', 'SALARY', 'HIRE_DATE') THEN
      RETURN UPPER(p_col);
    END IF;
    RAISE_APPLICATION_ERROR(-20001, 'Coloana de sortare nepermisa: ' || p_col);
  END;

  -- ciclul FETCH, EXIT, PUT_LINE, CLOSE (1.1, 2.1, 2.5, 4.2)
  PROCEDURE afiseaza(p_c IN SYS_REFCURSOR) IS
    v_nume employees.last_name%TYPE;
    v_sal  employees.salary%TYPE;
  BEGIN
    LOOP
      FETCH p_c INTO v_nume, v_sal;
      EXIT WHEN p_c%NOTFOUND;
      DBMS_OUTPUT.PUT_LINE('  ' || v_nume || ' ' || v_sal);
    END LOOP;
    CLOSE p_c;
  END;
BEGIN
  DBMS_OUTPUT.PUT_LINE('emp_pnu: ' || numar_linii('emp_pnu'));
  DBMS_OUTPUT.PUT_LINE('dep_pnu: ' || numar_linii('dep_pnu'));
  OPEN v_c FOR 'SELECT last_name, salary FROM employees WHERE department_id = :d ORDER BY '
               || coloana_valida('salary') USING 60;
  afiseaza(v_c);
END;
/
-- #endregion
