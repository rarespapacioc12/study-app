-- #region solutie
DECLARE
  v_proiecte test_pnu.proiecte_alocate%TYPE;
BEGIN
  -- 1. se citește colecția întreagă
  SELECT proiecte_alocate INTO v_proiecte FROM test_pnu WHERE cod_ang = 100;
  -- 2. se modifică în memorie
  v_proiecte(2) := 'Beta2';
  v_proiecte.EXTEND;
  v_proiecte(v_proiecte.LAST) := 'Zeta';
  -- 3. se rescrie colecția întreagă
  UPDATE test_pnu SET proiecte_alocate = v_proiecte WHERE cod_ang = 100;
END;
/
SELECT p.COLUMN_VALUE AS proiect
FROM   test_pnu t, TABLE(t.proiecte_alocate) p
WHERE  t.cod_ang = 100;
-- tipul este folosit de tabelul test_pnu: eroare
DROP TYPE proiect_pnu;
-- #endregion
