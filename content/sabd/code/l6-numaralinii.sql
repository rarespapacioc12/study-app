-- Lab 6, 2.3: numarul de linii al unui tabel ales la executie
-- #region solutie
DECLARE
  v_tabel VARCHAR2(200) := '&p_tabel';
  v_nr    PLS_INTEGER;
  e_nume_invalid EXCEPTION;
  PRAGMA EXCEPTION_INIT(e_nume_invalid, -44002);
BEGIN
  -- numele nu se poate lega: se valideaza, apoi se concateneaza
  EXECUTE IMMEDIATE 'SELECT COUNT(*) FROM ' || DBMS_ASSERT.SQL_OBJECT_NAME(v_tabel) INTO v_nr;
  DBMS_OUTPUT.PUT_LINE(v_tabel || ': ' || v_nr || ' linii');
EXCEPTION
  WHEN e_nume_invalid THEN
    DBMS_OUTPUT.PUT_LINE('Refuzat [' || v_tabel || ']: ' || SQLERRM);
END;
/
-- #endregion
