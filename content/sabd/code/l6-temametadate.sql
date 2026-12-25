-- Lab 6, tema 1: linii, coloane si primele trei coloane ale unui tabel din lista permisa
-- #region solutie
DECLARE
  v_tabel   VARCHAR2(200) := UPPER(TRIM('&p_tabel'));
  v_linii   PLS_INTEGER;
  v_coloane PLS_INTEGER;
BEGIN
  IF v_tabel IS NULL OR v_tabel NOT IN ('EMP_PNU', 'DEP_PNU', 'JOBS_PNU') THEN
    DBMS_OUTPUT.PUT_LINE('Tabel nepermis: ' || v_tabel);
    RETURN;
  END IF;
  EXECUTE IMMEDIATE 'SELECT COUNT(*) FROM ' || DBMS_ASSERT.SQL_OBJECT_NAME(v_tabel) INTO v_linii;
  -- numele tabelului este aici o valoare, deci cererea poate fi statica
  SELECT COUNT(*) INTO v_coloane FROM user_tab_columns WHERE table_name = v_tabel;
  DBMS_OUTPUT.PUT_LINE(v_tabel || ': ' || v_linii || ' linii, ' || v_coloane || ' coloane');
  FOR r IN (SELECT column_name FROM user_tab_columns
            WHERE table_name = v_tabel AND column_id <= 3 ORDER BY column_id) LOOP
    DBMS_OUTPUT.PUT_LINE('  ' || r.column_name);
  END LOOP;
END;
/
-- #endregion
