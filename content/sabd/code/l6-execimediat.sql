-- Lab 6, 2.2: LDD, LMD si SELECT cu EXECUTE IMMEDIATE
-- #region solutie
DECLARE
  v_nume VARCHAR2(30);
  v_nr   PLS_INTEGER;
BEGIN
  EXECUTE IMMEDIATE 'CREATE TABLE test_dyn_pnu (id NUMBER, nume VARCHAR2(30))';

  EXECUTE IMMEDIATE 'INSERT INTO test_dyn_pnu VALUES (:1, :2)' USING 1, 'Ana';
  DBMS_OUTPUT.PUT_LINE('Inserate: ' || SQL%ROWCOUNT);
  EXECUTE IMMEDIATE 'INSERT INTO test_dyn_pnu VALUES (:1, :2)' USING 2, 'Dan';
  DBMS_OUTPUT.PUT_LINE('Inserate: ' || SQL%ROWCOUNT);

  EXECUTE IMMEDIATE 'SELECT nume FROM test_dyn_pnu WHERE id = :i' INTO v_nume USING 1;
  DBMS_OUTPUT.PUT_LINE('Numele cu id 1: ' || v_nume);

  EXECUTE IMMEDIATE 'UPDATE test_dyn_pnu SET nume = UPPER(nume) WHERE id = :i RETURNING nume INTO :r'
    USING 2 RETURNING INTO v_nume;
  DBMS_OUTPUT.PUT_LINE('Actualizate: ' || SQL%ROWCOUNT || ', numele nou: ' || v_nume);

  EXECUTE IMMEDIATE 'DELETE FROM test_dyn_pnu WHERE id = :i' USING 1;
  DBMS_OUTPUT.PUT_LINE('Sterse: ' || SQL%ROWCOUNT);

  EXECUTE IMMEDIATE 'SELECT COUNT(*) FROM test_dyn_pnu' INTO v_nr;
  DBMS_OUTPUT.PUT_LINE('Linii ramase: ' || v_nr);

  EXECUTE IMMEDIATE 'DROP TABLE test_dyn_pnu PURGE';
END;
/
-- #endregion
SELECT COUNT(*) AS tabele_ramase FROM user_tables WHERE table_name = 'TEST_DYN_PNU';
PROMPT LDD scris direct in bloc
BEGIN
  DROP TABLE test_dyn_pnu;
END;
/
