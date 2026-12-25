-- #region solutie
CREATE GLOBAL TEMPORARY TABLE temp_table_pnu (
  id   NUMBER,
  text VARCHAR2(50))
ON COMMIT PRESERVE ROWS;

DECLARE
  TYPE t_linii IS TABLE OF temp_table_pnu%ROWTYPE INDEX BY PLS_INTEGER;
  v_linii t_linii;
BEGIN
  FOR i IN 1..500 LOOP
    v_linii(i).id   := i;
    v_linii(i).text := 'Linia ' || i;
  END LOOP;
  FORALL i IN 1..v_linii.COUNT
    INSERT INTO temp_table_pnu VALUES v_linii(i);   -- înregistrarea întreagă, fără paranteze
  DBMS_OUTPUT.PUT_LINE('Inserate: ' || SQL%ROWCOUNT);
END;
/
COMMIT;
SELECT COUNT(*) AS dupa_commit FROM temp_table_pnu;
-- în a doua conexiune, aceeași interogare dă 0
-- #endregion
