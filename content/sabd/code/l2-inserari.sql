-- #region solutie
-- LOOP
DECLARE
  i org_tab_pnu.cod_tab%TYPE := 1;
BEGIN
  LOOP
    INSERT INTO org_tab_pnu (cod_tab, text_tab)
    VALUES (i, 'Inregistrarea nr. ' || i);
    i := i + 1;
    EXIT WHEN i > 70;
  END LOOP;
END;
/
SELECT COUNT(*) AS linii, MIN(cod_tab) AS prima, MAX(cod_tab) AS ultima FROM org_tab_pnu;
DELETE FROM org_tab_pnu;
-- WHILE
DECLARE
  i org_tab_pnu.cod_tab%TYPE := 1;
BEGIN
  WHILE i <= 70 LOOP
    INSERT INTO org_tab_pnu (cod_tab, text_tab)
    VALUES (i, 'Inregistrarea nr. ' || i);
    i := i + 1;
  END LOOP;
END;
/
SELECT COUNT(*) AS linii, MIN(cod_tab) AS prima, MAX(cod_tab) AS ultima FROM org_tab_pnu;
-- #endregion
