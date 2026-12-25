-- #region solutie
DECLARE
  v_proiecte proiect_pnu := proiect_pnu();   -- inițializat, dar vid
BEGIN
  v_proiecte.EXTEND(5);                      -- loc pentru cinci elemente
  v_proiecte(1) := 'Alfa';
  v_proiecte(2) := 'Beta';
  v_proiecte(3) := 'Gama';
  v_proiecte(4) := 'Delta';
  v_proiecte(5) := 'Epsilon';
  INSERT INTO test_pnu VALUES (100, v_proiecte);
END;
/
SELECT * FROM test_pnu;
-- câte o linie pentru fiecare proiect
SELECT t.cod_ang, p.COLUMN_VALUE AS proiect
FROM   test_pnu t, TABLE(t.proiecte_alocate) p;
-- #endregion
