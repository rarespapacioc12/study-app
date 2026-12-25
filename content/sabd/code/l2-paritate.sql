-- #region solutie
-- 70 de comenzi UPDATE
BEGIN
  FOR i IN 1..70 LOOP
    IF MOD(i, 2) = 0 THEN
      UPDATE org_tab_pnu SET text_tab = 'par' WHERE cod_tab = i;
    ELSE
      UPDATE org_tab_pnu SET text_tab = 'impar' WHERE cod_tab = i;
    END IF;
  END LOOP;
END;
/
SELECT text_tab, COUNT(*) AS linii FROM org_tab_pnu GROUP BY text_tab ORDER BY text_tab;
-- o singura comanda UPDATE
BEGIN
  UPDATE org_tab_pnu
  SET    text_tab = CASE MOD(cod_tab, 2) WHEN 0 THEN 'par' ELSE 'impar' END;
  DBMS_OUTPUT.PUT_LINE(SQL%ROWCOUNT || ' linii cu un singur UPDATE');
END;
/
SELECT text_tab, COUNT(*) AS linii FROM org_tab_pnu GROUP BY text_tab ORDER BY text_tab;
-- #endregion
