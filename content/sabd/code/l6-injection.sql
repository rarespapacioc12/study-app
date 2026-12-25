-- Lab 6, 2.4: aceeasi valoare, concatenata si legata
-- #region solutie
DECLARE
  v_nume VARCHAR2(100) := q'[zzz' OR '1'='1]';
  v_sql  VARCHAR2(300);
  v_nr   PLS_INTEGER;
BEGIN
  -- GRESIT: textul utilizatorului devine cod SQL
  v_sql := 'SELECT COUNT(*) FROM emp_pnu WHERE last_name = ''' || v_nume || '''';
  DBMS_OUTPUT.PUT_LINE(v_sql);
  EXECUTE IMMEDIATE v_sql INTO v_nr;
  DBMS_OUTPUT.PUT_LINE('Concatenare: ' || v_nr);

  -- CORECT: textul ramane valoare
  EXECUTE IMMEDIATE 'SELECT COUNT(*) FROM emp_pnu WHERE last_name = :n' INTO v_nr USING v_nume;
  DBMS_OUTPUT.PUT_LINE('Variabila de legatura: ' || v_nr);
END;
/
-- #endregion
